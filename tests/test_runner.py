from __future__ import annotations

import respx
from httpx import Response

from core.runner import run_tests


@respx.mock
def test_run_tests_records_status_and_truncates_body():
    respx.get("http://example.test/users").mock(
        return_value=Response(200, text="x" * 500),
    )

    results = run_tests(
        [
            {
                "name": "GET /users - valid",
                "method": "GET",
                "url": "http://example.test/users",
                "params": {},
                "json": {},
            }
        ]
    )

    assert results == [
        {
            "name": "GET /users - valid",
            "status_code": 200,
            "response": "x" * 200,
        }
    ]


@respx.mock
def test_run_tests_records_errors():
    # Unmatched route => request will raise (connection error) under respx mocking
    results = run_tests(
        [
            {
                "name": "GET /missing - valid",
                "method": "GET",
                "url": "http://example.test/missing",
                "params": {},
                "json": {},
            }
        ]
    )

    assert results[0]["name"] == "GET /missing - valid"
    assert "error" in results[0]

