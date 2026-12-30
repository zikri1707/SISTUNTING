"""
cek_cv_smote.py
----------------
1. Menghitung ulang Stratified 5-Fold Cross-Validation untuk Skenario B (SMOTE-NC)
   pada TB/U, BB/TB, BB/U dan Model Ablasi (4 fitur) dengan menempatkan
   StandardScaler dan SMOTENC HANYA pada lipatan latih (lipatan validasi tetap data asli)
   untuk menghilangkan data leakage (angka bertanda † pada Tabel 4.7 dan Tabel 4.11).
2. Mengecek hasil GridSearchCV untuk ketiga target (TB/U, BB/TB, BB/U) dan kedua skenario
   (Skenario A tanpa SMOTE dan Skenario B dengan SMOTE-NC) untuk verifikasi Tabel 4.5.
"""

import json
import warnings
import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.model_selection import StratifiedKFold, train_test_split, GridSearchCV
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTENC
from imblearn.pipeline import Pipeline as ImbPipeline

warnings.filterwarnings("ignore")


class ColumnStandardScaler(BaseEstimator, TransformerMixin):
    """Standardize only specified numeric column indices while keeping column order."""

    def __init__(self, num_indices):
        self.num_indices = num_indices

    def fit(self, X, y=None):
        self.scaler_ = StandardScaler()
        self.scaler_.fit(X[:, self.num_indices])
        return self

    def transform(self, X):
        X_out = X.copy().astype(float)
        X_out[:, self.num_indices] = self.scaler_.transform(X[:, self.num_indices])
        return X_out


def build_models():
    rf_params = {"n_estimators": 100, "max_depth": 8, "min_samples_split": 2, "random_state": 42}
    xgb_params = {
        "n_estimators": 100,
        "learning_rate": 0.08,
        "max_depth": 5,
        "eval_metric": "mlogloss",
        "random_state": 42,
    }
    return {
        "Random Forest": RandomForestClassifier(**rf_params),
        "XGBoost": XGBClassifier(**xgb_params),
        "Stacking": StackingClassifier(
            estimators=[
                ("rf", RandomForestClassifier(**rf_params)),
                ("xgb", XGBClassifier(**xgb_params)),
            ],
            final_estimator=LogisticRegression(max_iter=500, solver="lbfgs", C=1.0, random_state=42),
            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
        ),
    }


def eval_leakfree_cv(X_df, y, cat_indices, num_indices, models_fn=build_models):
    X_train_df, _, y_train, _ = train_test_split(
        X_df, y, test_size=0.20, random_state=42, stratify=y
    )
    X_tr = X_train_df.values
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    results = {}
    for m_name in models_fn().keys():
        accs, f1s = [], []
        for tr_idx, val_idx in cv.split(X_tr, y_train):
            X_f_tr, y_f_tr = X_tr[tr_idx], y_train[tr_idx]
            X_f_val, y_f_val = X_tr[val_idx], y_train[val_idx]

            min_count = pd.Series(y_f_tr).value_counts().min()
            k_neigh = min(5, max(1, int(min_count) - 1))

            pipe = ImbPipeline([
                ("scaler", ColumnStandardScaler(num_indices)),
                ("smote", SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=k_neigh)),
                ("clf", models_fn()[m_name]),
            ])
            pipe.fit(X_f_tr, y_f_tr)
            y_pred = pipe.predict(X_f_val)
            accs.append(accuracy_score(y_f_val, y_pred))
            f1s.append(f1_score(y_f_val, y_pred, average="macro", zero_division=0))

        results[m_name] = {
            "cv_acc_mean": float(np.mean(accs)),
            "cv_acc_std": float(np.std(accs)),
            "cv_f1_mean": float(np.mean(f1s)),
            "cv_f1_std": float(np.std(f1s)),
        }
    return results


def main():
    df = pd.read_csv("c:/xampp/src/SKRIPSI/data/dataset_stunting_balita.csv")
    df_enc = df.copy()
    df_enc["jenis_kelamin"] = LabelEncoder().fit_transform(df_enc["jenis_kelamin"])
    df_enc["asi_eksklusif"] = LabelEncoder().fit_transform(df_enc["asi_eksklusif"])

    feature_cols = [
        "jenis_kelamin", "umur_bulan", "berat_lahir_kg", "panjang_lahir_cm",
        "asi_eksklusif", "berat_badan_kg", "tinggi_badan_cm",
    ]
    cat_indices = [0, 4]
    num_indices = [1, 2, 3, 5, 6]
    X_all = df_enc[feature_cols].copy()

    y_tbu = LabelEncoder().fit_transform(df["status_stunting_tbu"])
    y_bbtb = LabelEncoder().fit_transform(df["status_gizi_bbtb"].replace({"Gizi Lebih": "Berisiko Gizi Lebih"}))
    y_bbu = LabelEncoder().fit_transform(df["status_berat_bbu"])

    targets = {"TB/U": y_tbu, "BB/TB": y_bbtb, "BB/U": y_bbu}

    print("=== 1. LEAK-FREE 5-FOLD CV SKENARIO B (SMOTE-NC DI LIPATAN LATIH SAJA) ===", flush=True)
    cv_summary = {}
    for t_name, y in targets.items():
        res = eval_leakfree_cv(X_all, y, cat_indices, num_indices)
        cv_summary[t_name] = res
        print(f"\nTarget: {t_name}", flush=True)
        for m_name, m_res in res.items():
            print(
                f"  {m_name:<15} | CV Acc: {m_res['cv_acc_mean']:.4f} ± {m_res['cv_acc_std']:.4f} "
                f"| CV Macro F1: {m_res['cv_f1_mean']:.4f} ± {m_res['cv_f1_std']:.4f}",
                flush=True,
            )

    print("\n=== 2. LEAK-FREE 5-FOLD CV ABLASI (4 FITUR, TARGET TB/U) ===", flush=True)
    abl_cols = ["umur_bulan", "berat_lahir_kg", "panjang_lahir_cm", "asi_eksklusif"]
    X_abl = df_enc[abl_cols].copy()
    abl_res = eval_leakfree_cv(X_abl, y_tbu, cat_indices=[3], num_indices=[0, 1, 2])
    s = abl_res["Stacking"]
    print(
        f"  Stacking Ablasi | CV Acc: {s['cv_acc_mean']:.4f} ± {s['cv_acc_std']:.4f} "
        f"| CV Macro F1: {s['cv_f1_mean']:.4f} ± {s['cv_f1_std']:.4f}",
        flush=True,
    )

    print("\n=== 3. VERIFIKASI GRIDSEARCHCV PER TARGET & SKENARIO (TABEL 4.5) ===", flush=True)
    from itertools import product

    rf_grid = {
        "n_estimators": [50, 100, 200],
        "max_depth": [5, 8, 10, None],
        "min_samples_split": [2, 5, 10],
        "criterion": ["gini", "entropy"],
    }
    xgb_grid = {
        "n_estimators": [50, 100, 200],
        "learning_rate": [0.01, 0.05, 0.08, 0.1],
        "max_depth": [3, 5, 7],
        "subsample": [0.8, 1.0],
    }

    def iter_grid(grid):
        keys = list(grid.keys())
        for vals in product(*grid.values()):
            yield dict(zip(keys, vals))

    gs_summary = {}
    for t_name, y in targets.items():
        X_train_df, _, y_train, _ = train_test_split(
            X_all, y, test_size=0.20, random_state=42, stratify=y
        )
        X_tr = X_train_df.values
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        min_count = pd.Series(y_train).value_counts().min()
        min_fold_count = max(2, int(np.floor(min_count * 4 / 5)))
        k_neigh = min(5, max(1, min_fold_count - 1))

        # Precompute leak-free folds once per scenario (identical to ImbPipeline)
        folds_A, folds_B = [], []
        for tr_idx, val_idx in cv.split(X_tr, y_train):
            sc = ColumnStandardScaler(num_indices).fit(X_tr[tr_idx])
            X_f_tr = sc.transform(X_tr[tr_idx])
            X_f_val = sc.transform(X_tr[val_idx])
            y_f_tr, y_f_val = y_train[tr_idx], y_train[val_idx]
            folds_A.append((X_f_tr, y_f_tr, X_f_val, y_f_val))
            sm = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=k_neigh)
            X_f_tr_sm, y_f_tr_sm = sm.fit_resample(X_f_tr, y_f_tr)
            folds_B.append((X_f_tr_sm, y_f_tr_sm, X_f_val, y_f_val))

        gs_summary[t_name] = {}
        for scen, folds in [("A (Tanpa SMOTE)", folds_A), ("B (SMOTE-NC)", folds_B)]:
            best_rf_score, best_rf_params = -1.0, None
            for params in iter_grid(rf_grid):
                scores = []
                for X_f_tr, y_f_tr, X_f_val, y_f_val in folds:
                    clf = RandomForestClassifier(random_state=42, n_jobs=1, **params)
                    clf.fit(X_f_tr, y_f_tr)
                    scores.append(f1_score(y_f_val, clf.predict(X_f_val), average="macro", zero_division=0))
                mean_s = float(np.mean(scores))
                if mean_s > best_rf_score:
                    best_rf_score, best_rf_params = mean_s, params

            best_xgb_score, best_xgb_params = -1.0, None
            for params in iter_grid(xgb_grid):
                scores = []
                for X_f_tr, y_f_tr, X_f_val, y_f_val in folds:
                    clf = XGBClassifier(eval_metric="mlogloss", random_state=42, n_jobs=1, **params)
                    clf.fit(X_f_tr, y_f_tr)
                    scores.append(f1_score(y_f_val, clf.predict(X_f_val), average="macro", zero_division=0))
                mean_s = float(np.mean(scores))
                if mean_s > best_xgb_score:
                    best_xgb_score, best_xgb_params = mean_s, params

            gs_summary[t_name][scen] = {
                "RF": {"params": best_rf_params, "cv_f1": best_rf_score},
                "XGB": {"params": best_xgb_params, "cv_f1": best_xgb_score},
            }
            print(f"\n[{t_name} | {scen}]", flush=True)
            print(f"  RF  best (CV F1={best_rf_score:.4f}): {best_rf_params}", flush=True)
            print(f"  XGB best (CV F1={best_xgb_score:.4f}): {best_xgb_params}", flush=True)

    out = {"cv_smote_leakfree": cv_summary, "ablation_cv_leakfree": s, "gridsearch": gs_summary}
    with open("c:/xampp/src/SKRIPSI/cek_cv_smote_results.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("\nSaved results to c:/xampp/src/SKRIPSI/cek_cv_smote_results.json")


if __name__ == "__main__":
    main()
