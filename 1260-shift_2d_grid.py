 
 
class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        M, N = len(grid), len(grid[0])
# M is the number of rows
# N is the number of columns


        def posToVal(r,c):
                return r * N + c
        

#         This function converts a 2D grid position (r, c) to a 1D index.
# For example, in a 2x3 grid:
# The position (0, 0) would map to index 0, (0, 1) maps to 1, and (1, 0) maps to 3, etc.


        def valToPos(v):
                return [ v // N, v % N] 
        #  r, c

        res = [[0] * N for i in range(M)]
        for r in range(M):
              for c in range(N):
                    newVal = (posToVal(r,c) + k) % (M * N)
                    newR, newC = valToPos(newVal)
                    res[newR][newC] = grid[r][c]
        return res

