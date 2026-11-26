class Solution:
    def isClosed(self, grid, i, j):
        rows, cols = len(grid), len(grid[0])
        
        # Out of bounds -> not an Island
        if i < 0 or i >= rows or j < 0 or j >= cols:
            return False
        
        # Water or already visited -> neutral (True for AND combinations)
        if grid[i][j] != 0:
            return True


        # Mark as a visited BEFORE recursing so we never revisit
        grid[i][j] = 1

        on_border = (i == 0 or i == rows - 1 or j == 0 or j == cols - 1)

        up = self.isClosed(grid, i-1, j)
        down = self.isClosed(grid, i+1, j)
        left = self.isClosed(grid, i, j-1)
        right = self.isClosed(grid, i, j+1)

        return up and down and left and right and not on_border

    def closedIslands(self, grid: list[list[int]]) -> int:
        count = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0 and self.isClosed(grid, i, j):
                    count += 1
        return count;
