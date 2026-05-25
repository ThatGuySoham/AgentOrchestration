import pytest
from src.cli.main import build_parser, cli

def test_parser_initialization():
    """Ensure the parser builds without crashing."""
    parser = build_parser()
    assert parser is not None
    assert parser.description == "Agent Orchestrator CLI"

def test_parser_valid_commands():
    """Test that the parser correctly interprets valid simulated arguments."""
    parser = build_parser()
    
    args = parser.parse_args(["init", "my-test-agent"])
    assert args.command == "init"
    assert args.name == "my-test-agent"

    args = parser.parse_args(["deploy", "prod.yaml"])
    assert args.command == "deploy"
    assert args.manifest == "prod.yaml"

def test_cli_execution(capsys):
    """Test that the main CLI logic executes using injected arguments."""
    cli(["status"])
    captured = capsys.readouterr()
    
    assert "Checking agent status..." in captured.out