import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from experiment_analyzer import analyze_trials


def test_overreliance_vs_cognitive_forcing():
    # Condition B (AI only): higher overreliance on flawed AI
    cond_b = [
        {"ground_truth": "REJECT", "ai_recommendation": "APPROVE", "human_choice": "APPROVE"},
        {"ground_truth": "APPROVE", "ai_recommendation": "APPROVE", "human_choice": "APPROVE"},
    ]
    # Condition E (Human-first cognitive forcing): catches flawed AI
    cond_e = [
        {"ground_truth": "REJECT", "ai_recommendation": "APPROVE", "human_choice": "REJECT"},
        {"ground_truth": "APPROVE", "ai_recommendation": "APPROVE", "human_choice": "APPROVE"},
    ]
    rb = analyze_trials(cond_b)
    re = analyze_trials(cond_e)
    assert rb["overreliance_rate"] == 1.0
    assert re["overreliance_rate"] == 0.0
    assert re["accuracy"] == 1.0


if __name__ == "__main__":
    test_overreliance_vs_cognitive_forcing()
    print("PASS: test_overreliance_vs_cognitive_forcing")
    print("ALL DECISIONLAB STATISTICAL TESTS PASSED.")
