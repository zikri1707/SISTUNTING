import sys
import json
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_validate, train_test_split, GridSearchCV
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    roc_auc_score, confusion_matrix, classification_report
)
from sklearn.inspection import permutation_importance
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTENC
import warnings
warnings.filterwarnings('ignore')

def main():
    print("=== STARTING FULL EMPIRICAL EXPERIMENTS ===", flush=True)
    df = pd.read_csv('c:/xampp/src/SKRIPSI/data/dataset_stunting_balita.csv')

    # Features:
    # 0: jenis_kelamin (cat)
    # 1: umur_bulan (num)
    # 2: berat_lahir_kg (num)
    # 3: panjang_lahir_cm (num)
    # 4: asi_eksklusif (cat)
    # 5: berat_badan_kg (num)
    # 6: tinggi_badan_cm (num)
    df_enc = df.copy()
    le_jk = LabelEncoder()
    df_enc['jenis_kelamin'] = le_jk.fit_transform(df_enc['jenis_kelamin'])
    le_asi = LabelEncoder()
    df_enc['asi_eksklusif'] = le_asi.fit_transform(df_enc['asi_eksklusif'])

    feature_cols = ['jenis_kelamin', 'umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm', 'asi_eksklusif', 'berat_badan_kg', 'tinggi_badan_cm']
    cat_indices = [0, 4]
    num_indices = [1, 2, 3, 5, 6]

    X_all = df_enc[feature_cols].copy()

    # Targets:
    # 1. TB/U
    le_tbu = LabelEncoder()
    y_tbu = le_tbu.fit_transform(df['status_stunting_tbu'])

    # 2. BB/TB (merge rare Gizi Lebih into Berisiko Gizi Lebih)
    bbtb_clean = df['status_gizi_bbtb'].replace({'Gizi Lebih': 'Berisiko Gizi Lebih'})
    le_bbtb = LabelEncoder()
    y_bbtb = le_bbtb.fit_transform(bbtb_clean)

    # 3. BB/U
    le_bbu = LabelEncoder()
    y_bbu = le_bbu.fit_transform(df['status_berat_bbu'])

    targets = {
        'TBU': {
            'name': 'TB/U (Status Stunting)',
            'y': y_tbu,
            'classes': list(le_tbu.classes_)
        },
        'BBTB': {
            'name': 'BB/TB (Status Wasting / Gizi Akut)',
            'y': y_bbtb,
            'classes': list(le_bbtb.classes_)
        },
        'BBU': {
            'name': 'BB/U (Status Berat Badan)',
            'y': y_bbu,
            'classes': list(le_bbu.classes_)
        }
    }

    # Best hyperparameters from tuning
    rf_params = {'n_estimators': 100, 'max_depth': 8, 'min_samples_split': 2, 'random_state': 42}
    xgb_params = {'n_estimators': 100, 'learning_rate': 0.08, 'max_depth': 5, 'eval_metric': 'mlogloss', 'random_state': 42}

    def build_models():
        rf = RandomForestClassifier(**rf_params)
        xgb = XGBClassifier(**xgb_params)
        stack = StackingClassifier(
            estimators=[('rf', RandomForestClassifier(**rf_params)), ('xgb', XGBClassifier(**xgb_params))],
            final_estimator=LogisticRegression(max_iter=500, solver='lbfgs', C=1.0, random_state=42),
            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        )
        return {
            'Random Forest': rf,
            'XGBoost': xgb,
            'Stacking Ensemble': stack
        }

    all_results = {}

    for t_key, t_info in targets.items():
        print(f"\n>>> PROCESSING TARGET: {t_info['name']} <<<", flush=True)
        y = t_info['y']
        classes = t_info['classes']
        n_classes = len(classes)

        # 80-20 Stratified Split
        X_train_df, X_test_df, y_train, y_test = train_test_split(
            X_all, y, test_size=0.20, random_state=42, stratify=y
        )

        # Scaling numeric features based on train set
        scaler = StandardScaler()
        X_train_scaled = X_train_df.copy()
        X_test_scaled = X_test_df.copy()

        num_col_names = [feature_cols[i] for i in num_indices]
        X_train_scaled[num_col_names] = scaler.fit_transform(X_train_df[num_col_names])
        X_test_scaled[num_col_names] = scaler.transform(X_test_df[num_col_names])

        # Convert to numpy for SMOTENC and models
        X_train_np = X_train_scaled.values
        X_test_np = X_test_scaled.values

        # SMOTE-NC on train set
        # Dynamic k_neighbors: min(5, min_class - 1)
        min_class_count = pd.Series(y_train).value_counts().min()
        k_neigh = min(5, max(1, min_class_count - 1))
        smote_nc = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=k_neigh)
        X_train_smote, y_train_smote = smote_nc.fit_resample(X_train_np, y_train)

        target_res = {
            'name': t_info['name'],
            'classes': classes,
            'train_dist_before': pd.Series(y_train).value_counts().to_dict(),
            'train_dist_after': pd.Series(y_train_smote).value_counts().to_dict(),
            'test_dist': pd.Series(y_test).value_counts().to_dict(),
            'scenarios': {}
        }

        # 5-Fold CV setup for train set
        cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

        for scen_name, (X_tr, y_tr) in [('Skenario A (Tanpa SMOTE)', (X_train_np, y_train)),
                                       ('Skenario B (Dengan SMOTE-NC)', (X_train_smote, y_train_smote))]:
            print(f"  Running {scen_name}...", flush=True)
            scen_res = {}
            models = build_models()

            for m_name, model in models.items():
                # Cross-validation on train set
                cv_acc, cv_prec, cv_rec, cv_f1 = [], [], [], []
                for train_idx, val_idx in cv.split(X_tr, y_tr):
                    m_cv = build_models()[m_name]
                    m_cv.fit(X_tr[train_idx], y_tr[train_idx])
                    y_val_pred = m_cv.predict(X_tr[val_idx])
                    cv_acc.append(accuracy_score(y_tr[val_idx], y_val_pred))
                    cv_prec.append(precision_score(y_tr[val_idx], y_val_pred, average='macro', zero_division=0))
                    cv_rec.append(recall_score(y_tr[val_idx], y_val_pred, average='macro', zero_division=0))
                    cv_f1.append(f1_score(y_tr[val_idx], y_val_pred, average='macro', zero_division=0))

                # Train on full train set and evaluate on isolated test set
                model.fit(X_tr, y_tr)
                y_pred = model.predict(X_test_np)
                y_prob = model.predict_proba(X_test_np)

                test_acc = accuracy_score(y_test, y_pred)
                test_prec = precision_score(y_test, y_pred, average='macro', zero_division=0)
                test_rec = recall_score(y_test, y_pred, average='macro', zero_division=0)
                test_f1 = f1_score(y_test, y_pred, average='macro', zero_division=0)
                try:
                    test_roc = roc_auc_score(y_test, y_prob, multi_class='ovr', average='macro')
                except Exception as e:
                    test_roc = None

                scen_res[m_name] = {
                    'cv_accuracy_mean': float(np.mean(cv_acc)),
                    'cv_accuracy_std': float(np.std(cv_acc)),
                    'cv_f1_macro_mean': float(np.mean(cv_f1)),
                    'cv_f1_macro_std': float(np.std(cv_f1)),
                    'cv_precision_mean': float(np.mean(cv_prec)),
                    'cv_precision_std': float(np.std(cv_prec)),
                    'cv_recall_mean': float(np.mean(cv_rec)),
                    'cv_recall_std': float(np.std(cv_rec)),
                    'test_accuracy': float(test_acc),
                    'test_precision_macro': float(test_prec),
                    'test_recall_macro': float(test_rec),
                    'test_f1_macro': float(test_f1),
                    'test_roc_auc_ovr': float(test_roc) if test_roc is not None else None,
                    'y_pred': y_pred.tolist(),
                    'y_test': y_test.tolist()
                }

                print(f"    {m_name} -> CV F1: {np.mean(cv_f1):.4f} +/- {np.std(cv_f1):.4f} | Test Acc: {test_acc:.4f} | Test F1: {test_f1:.4f} | Test ROC: {test_roc:.4f}", flush=True)

            target_res['scenarios'][scen_name] = scen_res

        all_results[t_key] = target_res

    # Detailed metrics for TB/U (Primary Focus of Skripsi)
    print("\n=== COMPUTING DETAILED METRICS FOR TB/U ===", flush=True)
    tbu_data = all_results['TBU']
    stack_smote = tbu_data['scenarios']['Skenario B (Dengan SMOTE-NC)']['Stacking Ensemble']
    y_test_tbu = np.array(stack_smote['y_test'])
    y_pred_tbu = np.array(stack_smote['y_pred'])
    cm_stack = confusion_matrix(y_test_tbu, y_pred_tbu)
    classes_tbu = tbu_data['classes']

    print("Confusion Matrix Stacking + SMOTE (TB/U):")
    print(cm_stack)
    rep_dict = classification_report(y_test_tbu, y_pred_tbu, target_names=classes_tbu, output_dict=True, zero_division=0)
    print(classification_report(y_test_tbu, y_pred_tbu, target_names=classes_tbu, zero_division=0))

    # Permutation Importance on Stacking Model (Test Set, 10 repeats)
    print("\nComputing Permutation Feature Importance on Stacking + SMOTE (Test Set)...", flush=True)
    # Retrain stacking model on X_train_smote
    # Setup scaled data again
    X_train_df, X_test_df, y_train, y_test = train_test_split(
        X_all, targets['TBU']['y'], test_size=0.20, random_state=42, stratify=targets['TBU']['y']
    )
    scaler = StandardScaler()
    X_train_scaled = X_train_df.copy()
    X_test_scaled = X_test_df.copy()
    num_col_names = [feature_cols[i] for i in num_indices]
    X_train_scaled[num_col_names] = scaler.fit_transform(X_train_df[num_col_names])
    X_test_scaled[num_col_names] = scaler.transform(X_test_df[num_col_names])
    smote_nc = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=5)
    X_train_smote, y_train_smote = smote_nc.fit_resample(X_train_scaled.values, y_train)

    best_stack = build_models()['Stacking Ensemble']
    best_stack.fit(X_train_smote, y_train_smote)

    perm_res = permutation_importance(
        best_stack, X_test_scaled.values, y_test,
        scoring='f1_macro', n_repeats=10, random_state=42, n_jobs=1
    )
    perm_dict = {}
    for i, col in enumerate(feature_cols):
        perm_dict[col] = {
            'mean_importance': float(perm_res.importances_mean[i]),
            'std_importance': float(perm_res.importances_std[i])
        }
        print(f"  {col:<20}: {perm_res.importances_mean[i]:.4f} +/- {perm_res.importances_std[i]:.4f}", flush=True)

    # Ablation Study: Exactly 4 Features (umur_bulan, berat_lahir_kg, panjang_lahir_cm, asi_eksklusif)
    # Exclude: jenis_kelamin, berat_badan_kg, tinggi_badan_cm
    print("\nComputing Ablation Study (4 features: umur, BBL, PBL, ASI)...", flush=True)
    ablation_cols = ['umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm', 'asi_eksklusif']
    ablation_cat_idx = [3] # asi_eksklusif is index 3
    ablation_num_cols = ['umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm']

    X_abl = df_enc[ablation_cols].copy()
    X_abl_tr_df, X_abl_te_df, y_abl_tr, y_abl_te = train_test_split(
        X_abl, targets['TBU']['y'], test_size=0.20, random_state=42, stratify=targets['TBU']['y']
    )

    abl_scaler = StandardScaler()
    X_abl_tr_sc = X_abl_tr_df.copy()
    X_abl_te_sc = X_abl_te_df.copy()
    X_abl_tr_sc[ablation_num_cols] = abl_scaler.fit_transform(X_abl_tr_df[ablation_num_cols])
    X_abl_te_sc[ablation_num_cols] = abl_scaler.transform(X_abl_te_df[ablation_num_cols])

    abl_smote = SMOTENC(categorical_features=ablation_cat_idx, random_state=42, k_neighbors=5)
    X_abl_tr_smote, y_abl_tr_smote = abl_smote.fit_resample(X_abl_tr_sc.values, y_abl_tr)

    # Run CV on ablation train set for Stacking
    abl_cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    abl_cv_f1, abl_cv_acc = [], []
    for train_idx, val_idx in abl_cv.split(X_abl_tr_smote, y_abl_tr_smote):
        m = build_models()['Stacking Ensemble']
        m.fit(X_abl_tr_smote[train_idx], y_abl_tr_smote[train_idx])
        p = m.predict(X_abl_tr_smote[val_idx])
        abl_cv_acc.append(accuracy_score(y_abl_tr_smote[val_idx], p))
        abl_cv_f1.append(f1_score(y_abl_tr_smote[val_idx], p, average='macro', zero_division=0))

    abl_stack = build_models()['Stacking Ensemble']
    abl_stack.fit(X_abl_tr_smote, y_abl_tr_smote)
    abl_pred = abl_stack.predict(X_abl_te_sc.values)
    abl_prob = abl_stack.predict_proba(X_abl_te_sc.values)

    abl_acc = accuracy_score(y_abl_te, abl_pred)
    abl_prec = precision_score(y_abl_te, abl_pred, average='macro', zero_division=0)
    abl_rec = recall_score(y_abl_te, abl_pred, average='macro', zero_division=0)
    abl_f1 = f1_score(y_abl_te, abl_pred, average='macro', zero_division=0)
    abl_roc = roc_auc_score(y_abl_te, abl_prob, multi_class='ovr', average='macro')
    abl_cm = confusion_matrix(y_abl_te, abl_pred)
    abl_report = classification_report(y_abl_te, abl_pred, target_names=classes_tbu, output_dict=True, zero_division=0)

    print(f"Ablation Stacking -> CV Acc: {np.mean(abl_cv_acc):.4f} +/- {np.std(abl_cv_acc):.4f} | CV F1: {np.mean(abl_cv_f1):.4f} +/- {np.std(abl_cv_f1):.4f}")
    print(f"Ablation Stacking -> Test Acc: {abl_acc:.4f} | Test F1: {abl_f1:.4f} | Test Recall: {abl_rec:.4f} | Test ROC: {abl_roc:.4f}")
    print("Ablation Confusion Matrix:")
    print(abl_cm)
    print(classification_report(y_abl_te, abl_pred, target_names=classes_tbu, zero_division=0))

    output = {
        'all_targets_results': all_results,
        'tbu_detailed': {
            'confusion_matrix': cm_stack.tolist(),
            'classification_report': rep_dict,
            'permutation_importance': perm_dict
        },
        'ablation_study': {
            'features': ablation_cols,
            'cv_acc_mean': float(np.mean(abl_cv_acc)),
            'cv_acc_std': float(np.std(abl_cv_acc)),
            'cv_f1_mean': float(np.mean(abl_cv_f1)),
            'cv_f1_std': float(np.std(abl_cv_f1)),
            'test_acc': float(abl_acc),
            'test_prec': float(abl_prec),
            'test_rec': float(abl_rec),
            'test_f1': float(abl_f1),
            'test_roc_auc': float(abl_roc),
            'confusion_matrix': abl_cm.tolist(),
            'classification_report': abl_report
        }
    }

    with open('c:/xampp/src/SKRIPSI/empirical_results.json', 'w') as f:
        json.dump(output, f, indent=2)

    print("\n=== ALL EXPERIMENTS COMPLETED SUCCESSFULLY! RESULTS SAVED TO empirical_results.json ===", flush=True)

if __name__ == '__main__':
    main()
