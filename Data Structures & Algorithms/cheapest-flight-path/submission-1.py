class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        prices = [float("inf")] * n
        prices[src] = 0
        temp = prices.copy()
        
        for i in range(k+1):
            for s,d,p in flights:
                sToDPrice = prices[s] + p
                if sToDPrice < temp[d]:
                    temp[d] = sToDPrice
            prices = temp.copy()

        if prices[dst] == float("inf"):
            return -1
        return prices[dst]

            
                

                
