# 200. Number of Islands
# https://leetcode.com/problems/number-of-islands/description/
# Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

# An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

# Example 1:

# Input: grid = [
#   ["1","1","1","1","0"],
#   ["1","1","0","1","0"],
#   ["1","1","0","0","0"],
#   ["0","0","0","0","0"]
# ]
# Output: 1
# Example 2:

# Input: grid = [
#   ["1","1","0","0","0"],
#   ["1","1","0","0","0"],
#   ["0","0","1","0","0"],
#   ["0","0","0","1","1"]
# ]
# Output: 3


# Constraints:
# m == grid.length
# n == grid[i].length
# 1 <= m, n <= 300
# grid[i][j] is '0' or '1'.

from collections import deque

# grid = []

# rows = int(input("enter number of rows"))
# cols = int(input("enter number of columns"))
# for r in range(rows):
#     grid.append(list(map(int, input("enter row values").split())))

# grid = [list(map(int,input.split())) for _ in range(rows)]

def solution(grid):
    if not grid:
        return 0

    def bsf(r,c):
        q = deque()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        q.append((r,c))
        visited.add((r,c))

        while q:
            r,c = q.popleft()
            for r1,c1 in directions:
                r = r + r1
                c = c + c1
                if r in range(rows) and c in range(cols) and grid[r][c] == "1" and (r,c) not in visited:
                    q.append((r,c))
                    visited.add((r,c))

        




    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    island_count = 0
    for r in range(rows):
        for c in range(cols):
            if (r,c) not in visited and grid[r][c] == "1":
                bsf(r,c)
                island_count+=1

    return island_count





grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]

grid1 = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]


print(solution(grid),solution(grid1) )


