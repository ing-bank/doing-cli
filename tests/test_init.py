from doing.init._init import cmd_init, parse_reference


def test_parse_reference() -> None:
    """
    Test extracting info from a work item url.
    """
    url = "https://dev.azure.com/MyOrganization/MyProject/_workitems/edit/73554"
    assert parse_reference(url) == (
        "MyOrganization",
        "MyProject",
        "73554",
    )

    url = "https://dev.azure.com/MyOrganization/MyProject/_workitems/edit/73554/"
    assert parse_reference(url) == (
        "MyOrganization",
        "MyProject",
        "73554",
    )

    url = "https://dev.azure.com/MyOrganization/MyProject/_boards/board/t/"
    url += "MyTeam/Stories/?workitem=73554"
    assert parse_reference(url) == ("MyOrganization", "MyProject", "73554")


def test_cmd_init_creates_yaml_by_default(tmp_path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    cmd_init()
    assert (tmp_path / ".doing-cli-config.yaml").exists()
    assert not (tmp_path / ".doing-cli-config.yml").exists()


def test_cmd_init_keeps_existing_yml(tmp_path, monkeypatch) -> None:
    (tmp_path / ".doing-cli-config.yml").write_text("team: my team\n")
    monkeypatch.chdir(tmp_path)
    cmd_init()
    assert not (tmp_path / ".doing-cli-config.yaml").exists()
