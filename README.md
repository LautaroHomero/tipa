# tipa
API tester

## Desarrollo

Instalar deps del proyecto:

- `pip install -r requirements.txt`

Instalar deps de test:

- `pip install -r requirements-dev.txt`

Correr tests:

- `pytest`

## Demo API (para probar `main.py`)

Levantar un server local de ejemplo:

- `python3 demo_server.py --port 8000`

En otra terminal, correr el CLI contra ese server:

- `python3 main.py example_openapi.yaml http://127.0.0.1:8000`
