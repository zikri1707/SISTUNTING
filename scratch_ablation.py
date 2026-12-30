import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, StackingClassifier
from sklearn.linear_model import LogisticRegression
from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report

df = pd.read_csv(r'c:\xampp\src\SKRIPSI\data\dataset_stunting_balita.csv')
features_ablation = ['jenis_kelamin', 'asi_eksklusif', 'umur_bulan', 'berat_lahir_kg', 'panjang_lahir_cm']
target_col = 'status_stunting_tbu'

for col in ['jenis_kelamin', 'asi_eksklusif']:
    df[col] = LabelEncoder().fit_transform(df[col].astype(str))

le_target = LabelEncoder()
y = le_target.fit_transform(df[target_col])
X = pd.DataFrame(StandardScaler().fit_transform(df[features_ablation]), columns=features_ablation)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.20, random_state=42, stratify=y)
smote = SMOTE(random_state=42, k_neighbors=3)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)

rf = RandomForestClassifier(n_estimators=100, max_depth=8, random_state=42)
xgb = XGBClassifier(n_estimators=100, learning_rate=0.08, max_depth=5, eval_metric='mlogloss', random_state=42)
stacking = StackingClassifier(estimators=[('rf', rf), ('xgb', xgb)], final_estimator=LogisticRegression(max_iter=500), cv=5)

print("HASIL EKSPERIMEN ABLASI FITUR (TANPA BB & TB SEKARANG):")
for name, model in [('Random Forest (Ablasi)', rf), ('XGBoost (Ablasi)', xgb), ('Stacking (Ablasi)', stacking)]:
    model.fit(X_train_res, y_train_res)
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    prec = precision_score(y_test, preds, average='macro', zero_division=0)
    rec = recall_score(y_test, preds, average='macro', zero_division=0)
    f1 = f1_score(y_test, preds, average='macro', zero_division=0)
    print(f"{name:<25} | Acc: {acc:.4f} | Prec: {prec:.4f} | Recall: {rec:.4f} | F1: {f1:.4f}")
    if 'Stacking' in name:
        print("\nClassification Report Stacking (Ablasi):")
        print(classification_report(y_test, preds, target_names=le_target.classes_, zero_division=0))
