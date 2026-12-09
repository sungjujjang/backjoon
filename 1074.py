import sys
import math

input = sys.stdin.readline
sys.setrecursionlimit(1000000)

N, r, c = map(int, input().split())

pos = [(0, 0), (0, 1), (1, 0), (1, 1)]
count = [0]

def z(x, y, size):
    if size == 2:
        for i, j in pos:
            count[0] += 1
            if x+i == r and y+j == c:
                print(count[0]-1)
                return
    else:
        s = size//2
        
        if x <= r < x+s and y <= c < y+s:
            z(x, y, s)
        else:
            count[0] += s**2
            
        if x <= r < x+s and y+s <= c < y+2*s:
            z(x, y+s, s)
        else:
            count[0] += s**2
            
        if x+s <= r < x+2*s and y <= c < y+s:
            z(x+s, y, s)
        else:
            count[0] += s**2
                
        if x+s <= r < x+2*s and y+s <= c < y+2*s:
            z(x+s, y+s, s)
        else:
            count[0] += s**2

z(0, 0, 2**N)