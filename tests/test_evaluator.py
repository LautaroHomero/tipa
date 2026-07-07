from __future__ import annotations

from core.evaluator import evaluate_results


def test_evaluate_results_prints_score(capsys):
    evaluate_results(
        [
            {"name": "ok", "status_code": 200, "response": "ok"},
            {"name": "bad", "status_code": 500, "response": "boom"},
            {"name": "err", "error": "timeout"},
        ]
    )

    out = capsys.readouterr().out
    assert "Score:" in out

