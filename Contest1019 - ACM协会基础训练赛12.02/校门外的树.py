import sys


def solution():
    input_data = iter(sys.stdin.read().split())

    l = int(next(input_data))
    m = int(next(input_data))

    tree = [True] * (l + 1)
    for _ in range(m):
        u, v = int(next(input_data)), int(next(input_data))
        tree[u : v + 1] = [False] * (v - u + 1)

    print(sum(tree))


if __name__ == "__main__":
    solution()
