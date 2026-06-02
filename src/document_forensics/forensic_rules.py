def forensic_reason_codes(document: dict) -> list:
    reasons = []
    if document.get("texture_anomaly_score", 0) >= 0.7:
        reasons.append("Texture anomaly detected")
    if document.get("font_consistency_score", 1) <= 0.4:
        reasons.append("Font consistency concern")
    if document.get("compression_artifact_score", 0) >= 0.7:
        reasons.append("Suspicious compression artifacts")
    if document.get("metadata_anomaly_score", 0) >= 0.7:
        reasons.append("Metadata anomaly detected")
    if document.get("photo_replacement_risk_score", 0) >= 0.7:
        reasons.append("Potential photo replacement")
    return reasons
