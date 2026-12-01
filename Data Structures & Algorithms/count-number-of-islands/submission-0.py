class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        def dfs(x: int, y: int):
            if grid[y][x] == '0':
                return
            grid[y][x] = "0"
            dirs = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            for dx, dy in dirs:
                newX = x + dx
                newY = y + dy
                if 0 <= newX < len(grid[0]) and 0 <= newY < len(grid) and grid[newY][newX] == "1":
                    dfs(newX, newY)
                                 
        count = 0
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if grid[y][x] == "1":
                    count += 1
                    dfs(x, y)
                    
        return count