def facial_reason_codes(face: dict) -> list:
    reasons = []
    if face.get("face_similarity_score", 1) <= 0.5:
        reasons.append("Low face similarity between document and selfie")
    if face.get("face_detection_confidence", 1) <= 0.6:
        reasons.append("Low face detection confidence")
    return reasons
