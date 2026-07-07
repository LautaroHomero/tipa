import typer
from core.parser import load_spec
from core.generator import generate_tests
from core.runner import run_tests
from core.evaluator import evaluate_results
def run(spec_path: str, base_url: str):
    typer.echo(f"Loading spec: {spec_path}")
    typer.echo(f"Base URL: {base_url}")

    if not spec_path.endswith(".yaml") and not spec_path.endswith(".yml"):
        typer.echo("[red]Error: Spec file must be a YAML file.[/red]")
        raise typer.Exit(code=1)
    
    spec = load_spec(spec_path)
    print(spec)
    print(f"Spec loaded. Found {len(spec.get('paths', {}))} paths.")
    tests = generate_tests(spec, base_url)

    results = run_tests(tests)
    evaluate_results(results)

if __name__ == "__main__":
    typer.run(run)