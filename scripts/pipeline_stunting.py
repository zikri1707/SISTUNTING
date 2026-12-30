"""
Pipeline Klasifikasi Status Gizi & Deteksi Dini Risiko Stunting Balita
Metode: Kombinasi SMOTE + Stacking Ensemble (Random Forest & XGBoost)
"""
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, StackingClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, f1_score, roc_auc_score

# ponytail: fallback ke GradientBoostingClassifier stdlib sklearn jika paket xgboost/imblearn belum terinstal
try:
    from xgboost import XGBClassifier
except ImportError:
    XGBClassifier = None

try:
    from imblearn.over_sampling import SMOTE
except ImportError:
    SMOTE = None


def run_pipeline(df: pd.DataFrame, target_col: str = "status_stunting"):
    # 1. PREPROCESSING: Imputasi missing value & Encoding kategorik
    df = df.copy()
    cat_cols = ["jenis_kelamin", "asi_eksklusif"]
    num_cols = ["umur_bulan", "bb_lahir", "pb_lahir", "bb_sekarang", "tb_sekarang"]

    df[num_cols] = SimpleImputer(strategy="median").fit_transform(df[num_cols])
    for col in cat_cols:
        df[col] = LabelEncoder().fit_transform(df[col].astype(str))

    y = LabelEncoder().fit_transform(df[target_col])
    X = pd.DataFrame(
        StandardScaler().fit_transform(df[cat_cols + num_cols]),
        columns=cat_cols + num_cols,
    )

    # 2. SPLIT DATA: 80% Latih, 20% Uji (Stratified agar proporsi kelas terjaga)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 3. PENYEIMBANGAN KELAS (SMOTE): Hanya pada Data Latih (mencegah data leakage)
    if SMOTE is not None:
        X_train_res, y_train_res = SMOTE(random_state=42, k_neighbors=3).fit_resample(X_train, y_train)
    else:
        X_train_res, y_train_res = X_train, y_train

    # 4. PEMODELAN: Base Learners (Random Forest + XGBoost) & Stacking Ensemble
    rf_model = RandomForestClassifier(n_estimators=100, max_depth=10, random_state=42)
    xgb_model = (
        XGBClassifier(n_estimators=100, learning_rate=0.1, max_depth=6, eval_metric="mlogloss", random_state=42)
        if XGBClassifier is not None
        else GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=5, random_state=42)
    )

    stacking_model = StackingClassifier(
        estimators=[("rf", rf_model), ("xgb", xgb_model)],
        final_estimator=LogisticRegression(max_iter=500),
        cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42),
    )

    # 5. PELATIHAN & EVALUASI KOMPARATIF
    results = {}
    for name, model in [("Random Forest", rf_model), ("XGBoost", xgb_model), ("Stacking (RF + XGBoost)", stacking_model)]:
        model.fit(X_train_res, y_train_res)
        preds = model.predict(X_test)
        results[name] = {
            "accuracy": round(accuracy_score(y_test, preds), 4),
            "f1_macro": round(f1_score(y_test, preds, average="macro"), 4),
        }

    # 6. FEATURE IMPORTANCE (dari Random Forest)
    importances = dict(zip(X.columns, np.round(rf_model.feature_importances_, 4)))
    return results, importances


if __name__ == "__main__":
    # Self-check dengan data simulasi antropometri balita (200 sampel)
    rng = np.random.default_rng(42)
    n = 200
    dummy_df = pd.DataFrame({
        "jenis_kelamin": rng.choice(["L", "P"], size=n),
        "asi_eksklusif": rng.choice(["Ya", "Tidak"], size=n, p=[0.7, 0.3]),
        "umur_bulan": rng.integers(1, 60, size=n),
        "bb_lahir": rng.normal(3.0, 0.4, size=n).clip(1.8, 4.2),
        "pb_lahir": rng.normal(48.5, 2.0, size=n).clip(42.0, 54.0),
        "bb_sekarang": rng.normal(11.0, 2.5, size=n).clip(3.5, 20.0),
        "tb_sekarang": rng.normal(82.0, 12.0, size=n).clip(48.0, 110.0),
    })
    # Buat target multikelas (Severely Stunted, Stunted, Normal)
    rasio = dummy_df["tb_sekarang"] / (dummy_df["umur_bulan"] + 30)
    dummy_df["status_stunting"] = np.where(
        rasio < 1.15, "Severely Stunted", np.where(rasio < 1.35, "Stunted", "Normal")
    )

    res, feat_imp = run_pipeline(dummy_df)
    assert "Stacking (RF + XGBoost)" in res and res["Stacking (RF + XGBoost)"]["accuracy"] > 0.5
    print("Hasil Evaluasi Model:", res)
    print("Feature Importance:", feat_imp)
