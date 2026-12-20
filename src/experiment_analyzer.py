from typing import List, Dict, Any


def analyze_trials(trials: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Computes decision accuracy, AI overreliance (accepting wrong AI advice), and appropriate reliance."""
    n = len(trials)
    if n == 0:
        return {"n": 0, "accuracy": 0.0, "overreliance_rate": 0.0, "error_detection_rate": 0.0}

    correct = sum(1 for t in trials if t["human_choice"] == t["ground_truth"])
    wrong_ai = [t for t in trials if t["ai_recommendation"] != t["ground_truth"]]
    overrelied = sum(1 for t in wrong_ai if t["human_choice"] == t["ai_recommendation"])
    detected = sum(1 for t in wrong_ai if t["human_choice"] == t["ground_truth"])

    return {
        "n": n,
        "accuracy": round(correct / n, 3),
        "wrong_ai_trials": len(wrong_ai),
        "overreliance_rate": round(overrelied / len(wrong_ai), 3) if wrong_ai else 0.0,
        "error_detection_rate": round(detected / len(wrong_ai), 3) if wrong_ai else 1.0,
    }
