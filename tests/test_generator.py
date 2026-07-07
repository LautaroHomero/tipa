from __future__ import annotations

from core.generator import generate_tests


def test_generate_tests_creates_valid_and_empty_cases_per_endpoint():
    spec = {"paths": {"/users": {"get": {"summary": "Get users"}, "post": {"summary": "Create user"}}}}
    tests = generate_tests(spec, base_url="http://example.test")

    # 2 endpoints x (valid + empty payload) = 4 tests
    assert len(tests) == 4

    names = {t["name"] for t in tests}
    assert "GET /users - valid" in names
    assert "GET /users - empty payload" in names
    assert "POST /users - valid" in names
    assert "POST /users - empty payload" in names

    # URLs should be concatenated correctly
    assert all(t["url"] == "http://example.test/users" for t in tests)

