"""
PROGRAM PELATIHAN & EVALUASI KOMPARATIF MODEL SKRIPSI
Metode: Stacking Ensemble Learning (Random Forest + XGBoost) Berbasis SMOTE
Dataset: c:/xampp/src/SKRIPSI/data/dataset_stunting_balita.csv
"""
import os
import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE


def load_and_preprocess_data(csv_path: str):
    print("=" * 65)
    print("1. MEMUAT & MEMERIKSA DATASET")
    print("=" * 65)
    df = pd.read_csv(csv_path)
    print(f"Total baris data: {len(df)} sampel")
    print(f"Kolom dataset   : {list(df.columns)}")

    # Fitur Input & Target
    cat_features = ["jenis_kelamin", "asi_eksklusif"]
    num_features = ["umur_bulan", "berat_lahir_kg", "panjang_lahir_cm", "berat_badan_kg", "tinggi_badan_cm"]
    target_col = "status_stunting_tbu"

    print("\nDistribusi Kelas Target Sebelum Penyeimbangan:")
    print(df[target_col].value_counts())

    # Preprocessing
    df[num_features] = SimpleImputer(strategy="median").fit_transform(df[num_features])
    
    encoders = {}
    for col in cat_features:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col].astype(str))
        encoders[col] = le

    target_le = LabelEncoder()
    y = target_le.fit_transform(df[target_col])
    encoders[target_col] = target_le

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(df[cat_features + num_features])
    X = pd.DataFrame(X_scaled, columns=cat_features + num_features)

    return X, y, df, encoders, scaler


def run_experiment(X, y, target_le):
    print("\n" + "=" * 65)
    print("2. PEMBAGIAN DATA & EKSPERIMEN KOMPARATIF (BASELINE VS SMOTE)")
    print("=" * 65)

    # 80% Train, 20% Test (Stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=42, stratify=y
    )
    print(f"Jumlah Data Latih (80%): {len(X_train)} sampel")
    print(f"Jumlah Data Uji   (20%): {len(X_test)} sampel")

    # Terapkan SMOTE pada Data Latih
    min_class_samples = pd.Series(y_train).value_counts().min()
    k_neighbors = min(5, max(1, min_class_samples - 1))
    smote = SMOTE(random_state=42, k_neighbors=k_neighbors)
    X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)
    print(f"Jumlah Data Latih Pasca-SMOTE: {len(X_train_smote)} sampel")

    # Inisialisasi Base Models & Stacking Ensemble
    def get_models():
        rf = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
        xgb = XGBClassifier(
            n_estimators=100, learning_rate=0.08, max_depth=5, 
            eval_metric="mlogloss", random_state=42
        )
        stacking = StackingClassifier(
            estimators=[("rf", rf), ("xgb", xgb)],
            final_estimator=LogisticRegression(max_iter=500),
            cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
        )
        return {"Random Forest": rf, "XGBoost": xgb, "Stacking (RF + XGBoost)": stacking}

    results = []

    # Skenario A: Tanpa SMOTE (Baseline)
    print("\n--- SKENARIO A: PELATIHAN TANPA SMOTE (BASELINE) ---")
    models_baseline = get_models()
    for name, model in models_baseline.items():
        model.fit(X_train, y_train)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds, average="macro", zero_division=0)
        rec = recall_score(y_test, preds, average="macro", zero_division=0)
        f1 = f1_score(y_test, preds, average="macro", zero_division=0)
        results.append({
            "Skenario": "Tanpa SMOTE",
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1
        })
        print(f"[{name}] Akurasi: {acc:.4f} | Recall: {rec:.4f} | F1-Score: {f1:.4f}")

    # Skenario B: Dengan SMOTE
    print("\n--- SKENARIO B: PELATIHAN DENGAN SMOTE (PROPOSED) ---")
    models_smote = get_models()
    for name, model in models_smote.items():
        model.fit(X_train_smote, y_train_smote)
        preds = model.predict(X_test)
        acc = accuracy_score(y_test, preds)
        prec = precision_score(y_test, preds, average="macro", zero_division=0)
        rec = recall_score(y_test, preds, average="macro", zero_division=0)
        f1 = f1_score(y_test, preds, average="macro", zero_division=0)
        results.append({
            "Skenario": "Dengan SMOTE",
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1-Score": f1
        })
        print(f"[{name}] Akurasi: {acc:.4f} | Recall: {rec:.4f} | F1-Score: {f1:.4f}")

    # Rangkuman Hasil
    res_df = pd.DataFrame(results)
    print("\n" + "=" * 65)
    print("3. TABEL HASIL EKSPERIMEN KOMPARATIF (UNTUK BAB 4 SKRIPSI)")
    print("=" * 65)
    print(res_df.to_string(index=False))

    # Detail Evaluasi Model Terbaik (Stacking + SMOTE)
    best_model = models_smote["Stacking (RF + XGBoost)"]
    best_preds = best_model.predict(X_test)
    print("\n" + "=" * 65)
    print("4. DETAIL EVALUASI MODEL TERBAIK: STACKING (RF + XGBOOST) + SMOTE")
    print("=" * 65)
    target_names = [str(cls) for cls in target_le.classes_]
    print(classification_report(y_test, best_preds, target_names=target_names, zero_division=0))

    # Feature Importance dari Random Forest Base Model
    rf_trained = models_smote["Random Forest"]
    feat_imp = pd.Series(rf_trained.feature_importances_, index=X.columns).sort_values(ascending=False)
    print("\n" + "=" * 65)
    print("5. ANALISIS TINGKAT KEPENTINGAN FITUR (FEATURE IMPORTANCE)")
    print("=" * 65)
    for feat, val in feat_imp.items():
        print(f"{feat:<22}: {val*100:.2f}%")

    return best_model, res_df


if __name__ == "__main__":
    data_path = "c:/xampp/src/SKRIPSI/data/dataset_stunting_balita.csv"
    X, y, df, encoders, scaler = load_and_preprocess_data(data_path)
    best_model, res_df = run_experiment(X, y, encoders["status_stunting_tbu"])

    # Simpan model dan artefak untuk dipakai aplikasi
    os.makedirs("c:/xampp/src/SKRIPSI/models", exist_ok=True)
    joblib.dump(best_model, "c:/xampp/src/SKRIPSI/models/stacking_stunting_model.joblib")
    joblib.dump(scaler, "c:/xampp/src/SKRIPSI/models/scaler.joblib")
    joblib.dump(encoders, "c:/xampp/src/SKRIPSI/models/encoders.joblib")
    print("\nModel & Pipeline Preprocessing berhasil disimpan ke folder c:/xampp/src/SKRIPSI/models/")
