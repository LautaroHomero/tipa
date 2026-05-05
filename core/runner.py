import httpx

def run_tests(tests):
    results = []

    for test in tests:
        try:
            response = httpx.request(
                method=test["method"],
                url=test["url"],
                params=test.get("params"),
                json=test.get("json"),
                timeout=5.0
            )

            results.append({
                "name": test["name"],
                "status_code": response.status_code,
                "response": response.text[:200]
            })

        except Exception as e:
            results.append({
                "name": test["name"],
                "error": str(e)
            })

    return results