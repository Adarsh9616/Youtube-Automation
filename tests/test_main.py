import json
from click.testing import CliRunner
from youtube_automation.main import cli


def test_status_command():
    runner = CliRunner()
    result = runner.invoke(cli, ["status"])
    assert result.exit_code == 0
    assert "OpenAI API key configured" in result.output
    assert "YouTube channel configured" in result.output


def test_generate_help():
    runner = CliRunner()
    result = runner.invoke(cli, ["generate", "--help"])
    assert result.exit_code == 0
    assert "Generate a metadata draft for a video topic." in result.output
