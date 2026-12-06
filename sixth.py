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