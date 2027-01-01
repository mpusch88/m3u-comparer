from pathlib import Path

from src import file_processing


def test_playlist_paths_are_relative_to_the_playlist(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    folder = tmp_path / "collection"
    folder.mkdir()
    track = folder / "track one.wav"
    track.touch()
    other = tmp_path / "other.wav"
    other.touch()
    playlist = folder / "mix.m3u8"
    playlist.write_text(f"#EXTM3U\ntrack%20one.wav\n{other}\n", encoding="utf-8")
    monkeypatch.setattr(file_processing, "errors_file_name", str(tmp_path / "errors.txt"))
    monkeypatch.setattr(file_processing, "error_count", lambda: None)
    monkeypatch.setattr(file_processing, "extract_audio_metadata", lambda path: {"title": "Test"})

    rows = file_processing.process_input(str(playlist), recursive=False)

    assert [Path(row["file_path"]) for row in rows] == [track, other]
    assert [row["file_name"] for row in rows] == [track.name, other.name]
