"""
TRAIN AND SAVE ALL ARTIFACTS FOR SI-STUNTING APP
1. Full Stacking Model for TB/U (Stunting)
2. Full Stacking Model for BB/TB (Wasting)
3. Full Stacking Model for BB/U (Underweight)
4. Ablation Stacking Model for TB/U (4 features: Umur, BBL, PBL, ASI)
5. Encoders and Scalers
"""
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTENC

def train_and_save_all():
    print("=== TRAINING ALL PRODUCTION MODELS FOR SI-STUNTING APP ===")
    data_path = 'c:/xampp/src/SKRIPSI/data/dataset_stunting_balita.csv'
    df = pd.read_csv(data_path)

    df_enc = df.copy()
    le_jk = LabelEncoder()
    df_enc['jenis_kelamin'] = le_jk.fit_transform(df_enc['jenis_kelamin'])
    le_asi = LabelEncoder()
    df_enc['asi_eksklusif'] = le_asi.fit_transform(df_enc['asi_eksklusif'])

    full_features = ['jenis_kelamin', 'umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm', 'asi_eksklusif', 'berat_badan_kg', 'tinggi_badan_cm']
    cat_indices = [0, 4]
    num_cols = ['umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm', 'berat_badan_kg', 'tinggi_badan_cm']

    # Target encodings
    le_tbu = LabelEncoder()
    y_tbu = le_tbu.fit_transform(df['status_stunting_tbu'])

    bbtb_clean = df['status_gizi_bbtb'].replace({'Gizi Lebih': 'Berisiko Gizi Lebih'})
    le_bbtb = LabelEncoder()
    y_bbtb = le_bbtb.fit_transform(bbtb_clean)

    le_bbu = LabelEncoder()
    y_bbu = le_bbu.fit_transform(df['status_berat_bbu'])

    # Save encoders dict
    encoders = {
        'jenis_kelamin': le_jk,
        'asi_eksklusif': le_asi,
        'target_tbu': le_tbu,
        'target_bbtb': le_bbtb,
        'target_bbu': le_bbu,
        # backward compatibility key
        'status_stunting_tbu': le_tbu
    }

    # Best hyperparameters from tuning
    rf_params = {'n_estimators': 100, 'max_depth': 8, 'min_samples_split': 2, 'random_state': 42}
    xgb_params = {'n_estimators': 100, 'learning_rate': 0.08, 'max_depth': 5, 'eval_metric': 'mlogloss', 'random_state': 42}

    def build_stacking():
        return StackingClassifier(
            estimators=[
                ('rf', RandomForestClassifier(**rf_params)),
                ('xgb', XGBClassifier(**xgb_params))
            ],
            final_estimator=LogisticRegression(max_iter=500, solver='lbfgs', C=1.0, random_state=42),
            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        )

    # 1. Full Models (TB/U, BB/TB, BB/U)
    X_full = df_enc[full_features].copy()

    # Transform full features
    def scale_df(df_input, scaler_obj, cols):
        df_res = df_input.copy()
        df_res[cols] = scaler_obj.transform(df_input[cols])
        return df_res.values

    # Train TB/U (fit scaler_full strictly on 800 training samples)
    print("Training Model 1: Stacking TB/U (Stunting)...")
    X_tr_df, _, y_tr_tbu, _ = train_test_split(X_full, y_tbu, test_size=0.20, random_state=42, stratify=y_tbu)
    scaler_full = StandardScaler()
    scaler_full.fit(X_tr_df[num_cols])
    X_tr_sc = scale_df(X_tr_df, scaler_full, num_cols)
    smote_tbu = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=5)
    X_smote_tbu, y_smote_tbu = smote_tbu.fit_resample(X_tr_sc, y_tr_tbu)
    model_tbu = build_stacking()
    model_tbu.fit(X_smote_tbu, y_smote_tbu)

    # Train BB/TB
    print("Training Model 2: Stacking BB/TB (Wasting)...")
    X_tr_df_bbtb, _, y_tr_bbtb, _ = train_test_split(X_full, y_bbtb, test_size=0.20, random_state=42, stratify=y_bbtb)
    X_tr_sc_bbtb = scale_df(X_tr_df_bbtb, scaler_full, num_cols)
    smote_bbtb = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=5)
    X_smote_bbtb, y_smote_bbtb = smote_bbtb.fit_resample(X_tr_sc_bbtb, y_tr_bbtb)
    model_bbtb = build_stacking()
    model_bbtb.fit(X_smote_bbtb, y_smote_bbtb)

    # Train BB/U
    print("Training Model 3: Stacking BB/U (Underweight)...")
    X_tr_df_bbu, _, y_tr_bbu, _ = train_test_split(X_full, y_bbu, test_size=0.20, random_state=42, stratify=y_bbu)
    X_tr_sc_bbu = scale_df(X_tr_df_bbu, scaler_full, num_cols)
    smote_bbu = SMOTENC(categorical_features=cat_indices, random_state=42, k_neighbors=5)
    X_smote_bbu, y_smote_bbu = smote_bbu.fit_resample(X_tr_sc_bbu, y_tr_bbu)
    model_bbu = build_stacking()
    model_bbu.fit(X_smote_bbu, y_smote_bbu)

    # 4. Ablation Model (4 features: umur_bulan, berat_lahir_kg, panjang_lahir_cm, asi_eksklusif)
    print("Training Model 4: Stacking Ablation TB/U (4 features)...")
    abl_features = ['umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm', 'asi_eksklusif']
    abl_num_cols = ['umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm']
    abl_cat_idx = [3]

    X_abl = df_enc[abl_features].copy()
    X_abl_tr_df, _, y_abl_tr, _ = train_test_split(X_abl, y_tbu, test_size=0.20, random_state=42, stratify=y_tbu)
    scaler_abl = StandardScaler()
    scaler_abl.fit(X_abl_tr_df[abl_num_cols])
    X_abl_tr_sc = scale_df(X_abl_tr_df, scaler_abl, abl_num_cols)
    smote_abl = SMOTENC(categorical_features=abl_cat_idx, random_state=42, k_neighbors=5)
    X_abl_smote, y_abl_smote = smote_abl.fit_resample(X_abl_tr_sc, y_abl_tr)
    model_abl = build_stacking()
    model_abl.fit(X_abl_smote, y_abl_smote)

    # Save all models into c:/xampp/src/SKRIPSI/models/
    out_dir = 'c:/xampp/src/SKRIPSI/models'
    os.makedirs(out_dir, exist_ok=True)

    joblib.dump(model_tbu, os.path.join(out_dir, 'model_tbu.joblib'))
    joblib.dump(model_tbu, os.path.join(out_dir, 'stacking_stunting_model.joblib')) # backward compat
    joblib.dump(model_bbtb, os.path.join(out_dir, 'model_bbtb.joblib'))
    joblib.dump(model_bbu, os.path.join(out_dir, 'model_bbu.joblib'))
    joblib.dump(model_abl, os.path.join(out_dir, 'model_ablation_tbu.joblib'))

    joblib.dump(scaler_full, os.path.join(out_dir, 'scaler_full.joblib'))
    joblib.dump(scaler_full, os.path.join(out_dir, 'scaler.joblib')) # backward compat
    joblib.dump(scaler_abl, os.path.join(out_dir, 'scaler_ablation.joblib'))

    joblib.dump(encoders, os.path.join(out_dir, 'encoders.joblib'))

    print("ALL MODELS AND ARTIFACTS SUCCESSFULLY SAVED TO c:/xampp/src/SKRIPSI/models/!")

if __name__ == '__main__':
    train_and_save_all()
