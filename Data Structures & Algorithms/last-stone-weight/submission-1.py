import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq._heapify_max(stones)

        while len(stones) > 0:
            if len(stones) == 1:
                return stones[0]

            y = stones[0]
            heapq._heappop_max(stones)
            x = stones[0]
            heapq._heappop_max(stones)

            
            if x == y:
                continue
            elif x < y:
                stones.append(y - x)
                heapq._heapify_max(stones)
        return 0

    


    