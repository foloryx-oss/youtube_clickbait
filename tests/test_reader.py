from pathlib import Path

from reader import read_csv_files


def test_read_csv_files(tmp_path):
    csv_content = (
        "title,ctr,retention_rate,views\n"
        "Video 1,20,30,1000\n"
    )

    file_path = tmp_path / "data.csv"

    file_path.write_text(
        csv_content,
        encoding="utf-8",
    )

    result = read_csv_files([file_path])

    assert result == [
        {
            "title": "Video 1",
            "ctr": 20.0,
            "retention_rate": 30.0,
        }
    ]