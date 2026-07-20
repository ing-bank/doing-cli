from doing.cli import cli


def test_cli_entrypoint_name() -> None:
    assert cli.name == "cli"


def test_cli_commands_are_stable() -> None:
    expected_commands = {"init", "issue", "list", "open", "pr", "workon"}
    assert expected_commands.issubset(set(cli.commands.keys()))
