import typer
from rich.console import Console
from rich.panel import Panel

app = typer.Typer()
console = Console()


@app.callback()
def main() -> None:
    """SudoSage: a safety-gated natural-language sysadmin assistant."""


@app.command()
def hello() -> None:
    """Print a welcome banner to confirm the CLI is wired up."""
    console.print(
        Panel.fit(
            "[bold cyan]SudoSage[/bold cyan] is alive.",
            border_style="cyan",
        )
    )


if __name__ == "__main__":
    app()
