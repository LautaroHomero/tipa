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

    print(f"Executed {len(tests)} tests.")
    print(f"Success: {sum(1 for r in results if 'error' not in r and 200 <= r['status_code'] < 300)}")

    return results