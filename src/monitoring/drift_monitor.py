from dataclasses import dataclass

@dataclass
class MonitoringMetrics:
    feature_drift_score: float
    manual_review_rate: float
    false_positive_rate: float
    forgery_capture_rate: float

def monitoring_status(metrics: MonitoringMetrics) -> str:
    if metrics.feature_drift_score > 0.25:
        return "FEATURE_DRIFT_REVIEW_REQUIRED"
    if metrics.manual_review_rate > 0.40:
        return "MANUAL_REVIEW_RATE_REVIEW_REQUIRED"
    if metrics.false_positive_rate > 0.30:
        return "FALSE_POSITIVE_REVIEW_REQUIRED"
    return "STABLE"
