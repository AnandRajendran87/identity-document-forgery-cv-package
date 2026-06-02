import pandas as pd

def build_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["low_quality_flag"] = (df["image_quality_score"] <= 0.4).astype(int)
    df["ocr_mismatch_flag"] = (df["ocr_field_mismatch_score"] >= 0.7).astype(int)
    df["visual_tamper_flag"] = (df["visual_tamper_score"] >= 0.7).astype(int)
    df["low_face_match_flag"] = (df["face_similarity_score"] <= 0.5).astype(int)
    df["high_liveness_risk_flag"] = (df["liveness_risk_score"] >= 0.7).astype(int)
    return df
