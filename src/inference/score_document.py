import joblib
import pandas as pd
from src.features.build_features import build_features

FEATURES = [
    "image_quality_score", "layout_anomaly_score", "font_consistency_score",
    "texture_anomaly_score", "compression_artifact_score", "metadata_anomaly_score",
    "ocr_confidence_score", "ocr_field_mismatch_score", "barcode_consistency_score",
    "mrz_consistency_score", "photo_replacement_risk_score", "face_similarity_score",
    "liveness_risk_score", "device_risk_score", "low_quality_flag", "ocr_mismatch_flag",
    "visual_tamper_flag", "low_face_match_flag", "high_liveness_risk_flag"
]

def reason_codes(document: dict) -> list:
    reasons = []
    if document.get("visual_tamper_score", 0) >= 0.7:
        reasons.append("Visual tampering indicators detected")
    if document.get("layout_anomaly_score", 0) >= 0.7:
        reasons.append("Document layout anomaly")
    if document.get("ocr_field_mismatch_score", 0) >= 0.7:
        reasons.append("OCR field mismatch")
    if document.get("barcode_consistency_score", 1) <= 0.5:
        reasons.append("Barcode consistency concern")
    if document.get("photo_replacement_risk_score", 0) >= 0.7:
        reasons.append("Potential photo replacement")
    if document.get("face_similarity_score", 1) <= 0.5:
        reasons.append("Low face similarity")
    if document.get("liveness_risk_score", 0) >= 0.7:
        reasons.append("High liveness spoof risk")
    return reasons

def score_document(document: dict, model_path: str = "src/models/identity_document_forgery_model.joblib") -> dict:
    model = joblib.load(model_path)
    df = build_features(pd.DataFrame([document]))
    probability = float(model.predict_proba(df[FEATURES])[0][1])
    if probability >= 0.80:
        decision = "REJECT_OR_ESCALATE"
    elif probability >= 0.50:
        decision = "MANUAL_REVIEW"
    else:
        decision = "APPROVE_VERIFICATION"
    return {
        "identity_document_forgery_probability": round(probability, 4),
        "decision": decision,
        "reason_codes": reason_codes(document)
    }
