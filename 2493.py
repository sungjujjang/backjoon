import sys
import math
from collections import deque

input = sys.stdin.readline
sys.setrecursionlimit(1000000)

N = int(input())
tap = list(map(int, input().split()))
result = [0] * N

stack = deque([])

for i in range(N-1, -1, -1):
    while stack and stack[-1][1] < tap[i]:
        temp = stack.pop()
        result[temp[0]] = i+1
    stack.append((i, tap[i]))

print(*result)
