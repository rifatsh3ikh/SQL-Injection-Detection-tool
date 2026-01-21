def classify(detection_type):
    if detection_type == "time":
        return "HIGH"
    elif detection_type == "boolean":
        return "MEDIUM"
    elif detection_type == "error":
        return "LOW"
    return "INFO"
