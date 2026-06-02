def liveness_reason_codes(liveness: dict) -> list:
    reasons = []
    if liveness.get("liveness_risk_score", 0) >= 0.7:
        reasons.append("High liveness spoof risk")
    if liveness.get("replay_attack_indicator", 0) == 1:
        reasons.append("Possible replay attack")
    if liveness.get("printed_photo_indicator", 0) == 1:
        reasons.append("Possible printed photo spoof")
    if liveness.get("deepfake_risk_score", 0) >= 0.7:
        reasons.append("Deepfake risk indicator")
    return reasons
