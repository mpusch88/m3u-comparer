from src import utils


def test_initialize_error_log(tmp_path, monkeypatch, capsys):
    log = tmp_path / "reports" / "audio" / "errors.txt"
    monkeypatch.setattr(utils, "errors_file_name", str(log))

    utils.verify_error_file()
    utils.error_count()
    assert "Wrote 0 errors" in capsys.readouterr().out

    log.write_text("previous run\n", encoding="utf-8")
    utils.verify_error_file()
    assert log.read_text(encoding="utf-8") == "previous run\n"


def test_existing_output_directory(tmp_path, monkeypatch):
    log = tmp_path / "errors.txt"
    monkeypatch.setattr(utils, "errors_file_name", str(log))
    utils.verify_error_file()
    assert log.is_file()
