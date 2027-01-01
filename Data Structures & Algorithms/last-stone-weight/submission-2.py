import heapq

class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        max_heap = []
        for stone in stones:
            heapq.heappush(max_heap, -stone)
        while max_heap:
            if len(max_heap) > 1:
                if max_heap[0] == max_heap[1]:
                    heapq.heappop(max_heap)
                    heapq.heappop(max_heap)
                else:
                    x = heapq.heappop(max_heap)
                    y = heapq.heappop(max_heap)
                    heapq.heappush(max_heap, x-y)
            if len(max_heap) == 1:
                return -max_heap[0]
            if len(max_heap) == 0:
                return 0
                
