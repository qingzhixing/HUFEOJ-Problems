from __future__ import annotations

import atexit
import sys
from collections.abc import Iterator


class FastIO:
    def __init__(self) -> None:
        self._it: Iterator[str] = iter(sys.stdin.read().split())
        self._out: list[str] = []
        atexit.register(self.flush)  # 程序退出前自动 flush

    def next_str(self) -> str:
        """读下一个字符串"""
        return next(self._it)

    def next_int(self) -> int:
        """读下一个整数"""
        return int(next(self._it))

    def next_float(self) -> float:
        """读下一个浮点数"""
        return float(next(self._it))

    def next_list(self, n: int) -> list[int]:
        """一次读 n 个整数，返回列表"""
        return [int(next(self._it)) for _ in range(n)]

    def print(self, *args: object, sep: str = " ", end: str = "\n") -> None:
        """暂存输出，避免频繁 I/O"""
        self._out.append(sep.join(map(str, args)) + end)

    def flush(self) -> None:
        """一次性输出所有结果"""
        if self._out:
            sys.stdout.write("".join(self._out))
            self._out.clear()


def solution(io: FastIO) -> None:
    n = io.next_int()

    freq = [0] * 8
    target = set(io.next_list(7))

    for _ in range(n):
        buy = set(io.next_list(7))
        cnt = len(target & buy)
        freq[cnt] += 1
    io.print(*reversed(freq[1:]))


def main() -> None:
    io = FastIO()
    solution(io)


if __name__ == "__main__":
    main()
