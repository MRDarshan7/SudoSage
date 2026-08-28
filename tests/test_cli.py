from typer.testing import CliRunner

from sudosage.cli import app

runner = CliRunner()


def test_hello_prints_banner() -> None:
    result = runner.invoke(app, ["hello"])
    assert result.exit_code == 0
    assert "SudoSage" in result.stdout
