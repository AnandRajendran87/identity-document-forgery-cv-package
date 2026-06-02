def explain_document_risk(document: dict) -> dict:
    return {
        "explanation_type": "reason_code_and_visual_attribution_stub",
        "features_reviewed": list(document.keys()),
        "note": "Replace with Grad-CAM, SHAP, heatmaps, or another approved explainability method."
    }
