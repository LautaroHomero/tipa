from rich import print

def evaluate_results(results):
    success = 0

    for r in results:
        if "error" in r:
            print(f"[red]❌ {r['name']} → ERROR: {r['error']}[/red]")
        else:
            code = r["status_code"]

            if 200 <= code < 300:
                print(f"[green]✔ {r['name']} → {code}[/green]")
                success += 1
            elif 400 <= code < 500:
                print(f"[yellow]⚠ {r['name']} → {code}[/yellow]")
            else:
                print(f"[red]❌ {r['name']} → {code}[/red]")

    total = len(results)
    score = int((success / total) * 100) if total > 0 else 0

    print(f"\n📊 Score: {score}/100")