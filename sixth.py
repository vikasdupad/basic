



#Basic information of the person;
name = input("Enter your name: ")
age = input("Enter your age: ")
print("Hello, " + name + "! You are " + age + " years old.")

# personal information
name = "Vikas Dupad"
age = 20
cls = "Engineering"
native = "Holagundi"
clg_add = "Mysore University"
print(f"\nMyself {name}, {age} years old, studying  {cls} at {clg_add}.\nI'm from {native}. \n")

# update list
no = [1, 2, 3, 4, 5]
print(no[3])

#include your names first

def name():
    print( "Vikas Dupad")

def age():
    print( 20)  

def cls():
    print("Engineering")

def native():
    print("Holagundi")

def clg_add():
    print("Mysore University")
cls()
age()
clg_add()
native()
name()



from __future__ import annotations

import subprocess


def run_command(args: list[str], timeout: float = 10.0) -> tuple[int, str, str]:
    try:
        proc = subprocess.run(
            args,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )
        return proc.returncode, proc.stdout.strip(), proc.stderr.strip()
    except subprocess.TimeoutExpired as exc:
        return 124, "", f"Command timed out after {timeout}s: {exc.cmd}"


if __name__ == "__main__":
    code, out, err = run_command(["python3", "--version"])
    print(f"exit={code} out={out!r} err={err!r}")


def first_duplicate(items: list[int | str]) -> int | str | None:
    seen: set[int | str] = set()
    for item in items:
        if item in seen:
            return item
        seen.add(item)
    return None


print(first_duplicate(["a", "b", "c", "b", "a"]))  # "b"
print(first_duplicate([1, 2, 3, 4]))               # None

