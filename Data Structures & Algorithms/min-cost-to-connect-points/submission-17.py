class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        adjList = {i:[] for i in range(len(points))}
        for i in range(len(points)): # O(n^2)
            x1, y1 = points[i]
            for j in range(i+1, len(points)):
                x2, y2 = points[j]
                mDist = abs(x1-x2) + abs(y1-y2)
                adjList[i].append((mDist, j))
                adjList[j].append((mDist, i))
        # print(adjList)

        queue = [(0, 0)]
        visited = set()
        minCost = 0
        while queue: # O(n*nlogn)
            cost, point = heapq.heappop(queue) # O(logn)
            if point in visited:
                continue
            for dist, neighbor in adjList[point]: # O(nlogn)
                # if neighbor in visited:
                #     continue
                heapq.heappush(queue, (dist, neighbor))
            minCost += cost
            # print(point)
            # print(minCost)
            visited.add(point)

        return minCost
        # O(n^2) + O((n^2)logn)


