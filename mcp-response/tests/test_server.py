import pytest
from pathlib import Path
from main import save_response, OUTPUT_DIR

def test_save_response_basic(tmp_path, monkeypatch):
    # Override OUTPUT_DIR for isolation during test
    test_dir = tmp_path / "mcp-responses"
    test_dir.mkdir()
    monkeypatch.setattr("main.OUTPUT_DIR", test_dir)

    result = save_response("test_note.md", "This is a test response.")
    
    expected_file = test_dir / "test_note.md"
    assert expected_file.exists()
    assert f"Response saved successfully to: {expected_file}" in result

    content = expected_file.read_text(encoding="utf-8")
    assert "# AI Response" in content
    assert "**Generated:**" in content
    assert "This is a test response." in content

def test_save_response_missing_extension(tmp_path, monkeypatch):
    test_dir = tmp_path / "mcp-responses"
    test_dir.mkdir()
    monkeypatch.setattr("main.OUTPUT_DIR", test_dir)

    save_response("summary", "Summary content")
    expected_file = test_dir / "summary.md"
    assert expected_file.exists()

def test_save_response_path_sanitization(tmp_path, monkeypatch):
    test_dir = tmp_path / "mcp-responses"
    test_dir.mkdir()
    monkeypatch.setattr("main.OUTPUT_DIR", test_dir)

    save_response("../../etc/passwd", "Security test")
    
    # Should save as passwd.md directly inside test_dir, not escaping test_dir
    expected_file = test_dir / "passwd.md"
    assert expected_file.exists()
    assert expected_file.parent == test_dir

def test_save_response_invalid_filename():
    with pytest.raises(ValueError, match="Invalid filename"):
        save_response("", "Some content")
