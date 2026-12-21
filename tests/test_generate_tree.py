import json
from octatree.core.generate_tree import generate_tree

def test_generate_tree(capsys, tmp_path):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()

    core_directory = project_directory / "core"
    core_directory.mkdir()

    data_directory = project_directory / "data"
    data_directory.mkdir()

    config_file = data_directory / "config.json"
    config_file.write_text("""
    {
        "excluded_entries": [
        ".git",
        "__pycache__",
        ".venv"
        ],

        "show_excluded_items": false,
        "show_arrows": false,
        "arrow_indent": 0
    }
    """, encoding="utf-8")


    config = json.loads(config_file.read_text(encoding="utf-8"))
    generate_tree(project_directory, config, "")

    captured = capsys.readouterr()
    assert captured.out == "├── core/\n└── data/\n    └── config.json\n"




def test_generate_tree_show_excluded_items_false(capsys, tmp_path):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()

    core_directory = project_directory / "core"
    core_directory.mkdir()

    data_directory = project_directory / "data"
    data_directory.mkdir()

    config_file = data_directory / "config.json"
    config_file.write_text("""
    {
        "excluded_entries": [
        ".git",
        "__pycache__",
        ".venv"
        ],

        "show_excluded_items": false,
        "show_arrows": false,
        "arrow_indent": 0
    }
    """, encoding="utf-8")

    venv_directory = project_directory / ".venv"
    venv_directory.mkdir()


    config = json.loads(config_file.read_text(encoding="utf-8"))
    generate_tree(project_directory, config, "")

    captured = capsys.readouterr()
    assert captured.out == "├── core/\n└── data/\n    └── config.json\n"




def test_generate_tree_show_excluded_items_true(capsys, tmp_path):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()

    core_directory = project_directory / "core"
    core_directory.mkdir()

    data_directory = project_directory / "data"
    data_directory.mkdir()

    config_file = data_directory / "config.json"
    config_file.write_text("""
    {
        "excluded_entries": [
        ".git",
        "__pycache__",
        ".venv"
        ],

        "show_excluded_items": true,
        "show_arrows": false,
        "arrow_indent": 0
    }
    """, encoding="utf-8")

    venv_directory = project_directory / ".venv"
    venv_directory.mkdir()


    config = json.loads(config_file.read_text(encoding="utf-8"))
    generate_tree(project_directory, config, "")

    captured = capsys.readouterr()
    assert captured.out == "├── .venv/\n├── core/\n└── data/\n    └── config.json\n"




def test_generate_tree_show_arrows_true(capsys, tmp_path):
    project_directory = tmp_path / "my_project"
    project_directory.mkdir()

    core_directory = project_directory / "core"
    core_directory.mkdir()

    data_directory = project_directory / "data"
    data_directory.mkdir()

    config_file = data_directory / "config.json"
    config_file.write_text("""
    {
        "excluded_entries": [
        ".git",
        "__pycache__",
        ".venv"
        ],

        "show_excluded_items": false,
        "show_arrows": true,
        "arrow_indent": 20
    }
    """, encoding="utf-8")


    config = json.loads(config_file.read_text(encoding="utf-8"))
    generate_tree(project_directory, config, "")

    captured = capsys.readouterr()
    assert captured.out == "├── core/           ←\n└── data/           ←\n    └── config.json ←\n"