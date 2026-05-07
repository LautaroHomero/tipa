import yaml

def load_spec(path: str):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def extract_endpoints(spec):
    paths = spec.get("paths", {})
    endpoints = []
    
    for path, methods in paths.items():
        for method, details in methods.items():
            endpoints.append({
                "path": path,
                "method": method.upper(),
                "params": details.get("parameters", []),
                "requestBody": details.get("requestBody", {})
            })

    return endpoints