from core.parser import extract_endpoints

def generate_tests(spec, base_url):
    endpoints = extract_endpoints(spec)
    tests = []

    for ep in endpoints:
        url = base_url + ep["path"]

        # Test válido básico
        tests.append({
            "name": f"{ep['method']} {ep['path']} - valid",
            "method": ep["method"],
            "url": url,
            "params": {},
            "json": {}
        })

        # Edge case simple (payload vacío)
        tests.append({
            "name": f"{ep['method']} {ep['path']} - empty payload",
            "method": ep["method"],
            "url": url,
            "params": {},
            "json": None
        })

    return tests