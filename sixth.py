#include your names first
def first_duplicate(items: list[int | str]) -> int | str | None:
    seen: set[int | str] = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


print(first_duplicate(["a", "b", "c", "b", "a"]))  # "b"
print(first_duplicate([1, 2, 3, 4]))               # None