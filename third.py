#this is a very basic practice file, to understand how github and git are connected with each other..

a = [54,76,23,88,354,887,24]
b = sorted(a)
print(b)
b.reverse()
print(b)
print(a.count(10))

n = []
i = 0
for i in range(1,11):
    n.insert(i,i*i)
print(n)
print("\nTuple concepts;")
t = (10,20,30,40,50)
print(t[2])
print(t[4])
print(t[1:4:2])
a = list(t)
print(a)
a.append(54)
a.insert(2,89)
a.pop(5)
a.remove(20)
print(a)
a.sort()
b = tuple(a)
print(b)
print("\nSets concepts;")
s = {10,20,30,40,50}
print(s)
s.add(48)
print(s)
s.remove(10)
print(s)
s.discard(45)
print(s)
s.pop()
print(s)
a = list(s)
print(a)
b = set(a)
print(b)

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

