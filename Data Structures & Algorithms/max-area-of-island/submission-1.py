class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        trueMax = 0
        currMax = 0  

        def dfs(x: int, y: int):
            if grid[y][x] == 0:
                return
            nonlocal currMax 
            currMax += 1
            grid[y][x] = 0
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dx, dy in dirs:
                newX = x + dx
                newY = y + dy
                if 0 <= newX < len(grid[0]) and 0 <= newY < len(grid) and grid[newY][newX] == 1:
                    dfs(newX, newY)
                                 
        
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == 1:
                    dfs(x, y)
                    trueMax = max(currMax, trueMax)
                    currMax = 0
                    
        return trueMax