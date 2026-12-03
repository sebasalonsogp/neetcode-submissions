class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        visited = set() #(r, c)

        
        count = 0
        for cur_row in range(len(grid)):
            for cur_col in range(len(grid[0])):
                cur = grid[cur_row][cur_col]
                if cur == '0' or (cur_row,cur_col) in visited:
                    continue
                queue = deque([(cur_row,cur_col)])
                while queue:
                    point = queue.popleft()
                    row, col = point[0],point[1]
                    

                    left, right, up, down = (row, col-1), (row, col+1),(row-1,col), (row+1, col)
                    if self.isValid(row-1, col,grid) and up not in visited:
                        queue.append(up)
                        visited.add(up)
                    if self.isValid(row+1,col,grid) and down not in visited:
                        queue.append(down)
                        visited.add(down)
                    if self.isValid(row,col-1,grid) and left not in visited:
                        queue.append(left)
                        visited.add(left)
                    if self.isValid(row,col+1,grid) and right not in visited:
                        queue.append(right)
                        visited.add(right)
                count+=1
        
        return count


    def isValid(self, row,col,grid):
        
        return row > -1 and col > -1 and row < len(grid) and col < len(grid[0]) and grid[row][col] == '1'