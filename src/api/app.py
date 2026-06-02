from fastapi import FastAPI
from pydantic import BaseModel
from src.inference.score_document import score_document

app = FastAPI(title="Identity Document Forgery Detection API")

class IdentityDocumentFeatures(BaseModel):
    image_quality_score: float
    layout_anomaly_score: float
    font_consistency_score: float
    texture_anomaly_score: float
    compression_artifact_score: float
    metadata_anomaly_score: float
    ocr_confidence_score: float
    ocr_field_mismatch_score: float
    barcode_consistency_score: float
    mrz_consistency_score: float
    photo_replacement_risk_score: float
    face_similarity_score: float
    liveness_risk_score: float
    device_risk_score: float
    visual_tamper_score: float

@app.get("/")
def health_check():
    return {"status": "ok", "service": "identity-document-forgery-cv"}

@app.post("/score-document")
def score(document: IdentityDocumentFeatures):
    return score_document(document.model_dump())
