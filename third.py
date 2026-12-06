#this is a very basic practice file, to understand how github and git are connected with each other..
from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path


def iter_error_lines(log_path: str | Path, keyword: str = "ERROR") -> Iterator[str]:
    path = Path(log_path)
    with path.open("r", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            if keyword in line:
                yield line.rstrip("\r\n")


if __name__ == "__main__":
    sample_log = Path("app.log")
    sample_log.write_text("INFO start\nERROR disk full\nINFO ok\n", encoding="utf-8")
    for err_line in iter_error_lines(sample_log):
        print(err_line)