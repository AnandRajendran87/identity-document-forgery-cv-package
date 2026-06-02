def validate_ocr_fields(fields: dict) -> list:
    issues = []
    if not fields.get("document_number"):
        issues.append("Missing document number")
    if not fields.get("expiration_date"):
        issues.append("Missing expiration date")
    if fields.get("ocr_confidence", 1.0) < 0.75:
        issues.append("Low OCR confidence")
    if fields.get("barcode_match", 1) == 0:
        issues.append("Barcode does not match OCR fields")
    if fields.get("mrz_match", 1) == 0:
        issues.append("MRZ does not match OCR fields")
    return issues
