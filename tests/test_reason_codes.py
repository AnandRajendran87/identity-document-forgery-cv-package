from src.inference.score_document import reason_codes

def test_photo_replacement_reason_code():
    reasons = reason_codes({
        "visual_tamper_score": 0.1,
        "layout_anomaly_score": 0.1,
        "ocr_field_mismatch_score": 0.1,
        "barcode_consistency_score": 1,
        "photo_replacement_risk_score": 0.9,
        "face_similarity_score": 0.9,
        "liveness_risk_score": 0.1
    })
    assert "Potential photo replacement" in reasons
