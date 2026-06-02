import cv2
import numpy as np

def preprocess_document(image_path: str):
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Image not found: {image_path}")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    denoised = cv2.fastNlMeansDenoising(gray)
    enhanced = cv2.equalizeHist(denoised)
    resized = cv2.resize(enhanced, (1024, 640))
    return resized

def quality_score(image: np.ndarray) -> float:
    blur = cv2.Laplacian(image, cv2.CV_64F).var()
    return min(float(blur / 1000.0), 1.0)
