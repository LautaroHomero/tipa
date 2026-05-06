from __future__ import annotations

import textwrap

from core.parser import extract_endpoints, load_spec


def test_load_spec(tmp_path):
    spec_path = tmp_path / "spec.yaml"
    spec_path.write_text(
        textwrap.dedent(
            """
            openapi: 3.0.0
            info:
              title: Test API
              version: 1.0.0
            paths:
              /users:
                get:
                  summary: Get users
            """
        ).lstrip()
    )

    spec = load_spec(str(spec_path))
    assert spec["openapi"] == "3.0.0"
    assert "/users" in spec["paths"]


def test_extract_endpoints_includes_methods_uppercase():
    spec = {
        "paths": {
            "/users": {
                "get": {"summary": "Get users"},
                "post": {
                    "summary": "Create user",
                    "parameters": [{"name": "q", "in": "query"}],
                },
            }
        }
    }

    endpoints = extract_endpoints(spec)
    assert {"path": "/users", "method": "GET", "params": [], "requestBody": {}} in endpoints
    assert {
        "path": "/users",
        "method": "POST",
        "params": [{"name": "q", "in": "query"}],
        "requestBody": {},
    } in endpoints

