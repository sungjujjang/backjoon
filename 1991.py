import sys

input = sys.stdin.readline

N = int(input())

tree = {}

for _ in range(N):
    node, left, right = input().split()
    tree[node] = (left, right)


def pre(node):
    if node == ".":
        return

    print(node, end="")
    pre(tree[node][0])
    pre(tree[node][1])


def middle(node):
    if node == ".":
        return

    middle(tree[node][0])
    print(node, end="")
    middle(tree[node][1])


def last(node):
    if node == ".":
        return

    last(tree[node][0])
    last(tree[node][1])
    print(node, end="")


pre("A")
print()

middle("A")
print()

last("A")
print()