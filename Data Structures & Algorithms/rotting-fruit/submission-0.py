class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        time = 0
        q = collections.deque()
        fresh = 0


        rows, cols = len(grid), len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh+=1
                elif grid[r][c] == 2:
                    q.append([r,c])
        
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while q and fresh > 0:
            for _ in range(len(q)):
                row, col = q.popleft()

                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh-=1
                        q.append([nr,nc])

                
            time+=1
        
        return -1 if fresh>0 else time