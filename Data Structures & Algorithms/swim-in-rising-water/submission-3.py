class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        n = len(grid)
        visited = set()
        heap = [(grid[0][0], 0, 0)]
        visited.add((0,0))

        def addNeighbors(r, c, prevElevation):
            directions = [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]
            for x,y in directions:
                if x < 0 or x >= n or y < 0 or y >= n or (x,y) in visited:
                    continue
                visited.add((x,y))
                currElevation = grid[x][y]
                heapq.heappush(heap, (max(prevElevation, currElevation), x, y))

        while heap:
            h, r, c = heapq.heappop(heap)
            if r == n-1 and c == n-1:
                return h

            addNeighbors(r,c,h)
        
        return -1
