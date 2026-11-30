
import sys
from collections import deque

input = sys.stdin.readline

priority = {
    "+": 1,
    "-": 1,
    "*": 2,
    "/": 2
}

stack = deque()
result = ""

sti = input().strip()

for s in sti:
    if s.isalpha():
        result += s

    elif s == "(":
        stack.append(s)

    elif s == ")":
        while stack and stack[-1] != "(":
            result += stack.pop()
        stack.pop()

    else:
        while (
            stack
            and stack[-1] != "("
            and priority[stack[-1]] >= priority[s]
        ):
            result += stack.pop()

        stack.append(s)

while stack:
    result += stack.pop()

print(result)
