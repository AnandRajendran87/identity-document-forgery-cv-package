import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
from src.features.build_features import build_features

DATA_PATH = "data/sample/sample_identity_documents.csv"
MODEL_PATH = "src/models/identity_document_forgery_model.joblib"

FEATURES = [
    "image_quality_score", "layout_anomaly_score", "font_consistency_score",
    "texture_anomaly_score", "compression_artifact_score", "metadata_anomaly_score",
    "ocr_confidence_score", "ocr_field_mismatch_score", "barcode_consistency_score",
    "mrz_consistency_score", "photo_replacement_risk_score", "face_similarity_score",
    "liveness_risk_score", "device_risk_score", "low_quality_flag", "ocr_mismatch_flag",
    "visual_tamper_flag", "low_face_match_flag", "high_liveness_risk_flag"
]

def train():
    df = build_features(pd.read_csv(DATA_PATH))
    X = df[FEATURES]
    y = df["forgery_label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.30, random_state=42
    )
    model = RandomForestClassifier(n_estimators=200, random_state=42, class_weight="balanced")
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))
    joblib.dump(model, MODEL_PATH)

if __name__ == "__main__":
    train()
