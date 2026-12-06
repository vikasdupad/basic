

#
def name():
    print("Vikas Dupad")
    print("This is my first python program")

name()

print("Hello, world!")
print("vikas dupad")

print("Vikas Dupad")
print("Mallikarjuna Dupada")

print("Vikasa\n Dupada")

print("Vikasa\nDupada")

print("Vikas",end=" ")
print("Dupad")


from __future__ import annotations

import random
import time
from typing import Callable, TypeVar

T = TypeVar("T")


def retry(
    fn: Callable[[], T],
    retries: int = 3,
    base_delay: float = 0.5,
    retry_on: tuple[type[Exception], ...] = (Exception,),
) -> T:
    for attempt in range(retries + 1):
        try:
            return fn()
        except retry_on:
            if attempt == retries:
                raise
            jitter = random.uniform(0, base_delay * 0.25)
            sleep_for = base_delay * (2**attempt) + jitter
            time.sleep(sleep_for)
    raise RuntimeError("Unreachable")

