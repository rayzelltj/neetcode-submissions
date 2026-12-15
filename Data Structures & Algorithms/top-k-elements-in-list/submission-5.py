class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for n in nums:
            frequency[n] = frequency.get(n, 0) + 1
        
        heap = []
        for num, count in frequency.items():
            heapq.heappush(heap, (count, num))
            if len(heap)>k:
                heapq.heappop(heap)
        
        result = []
        for count, num in heap:
            result.append(num)
        return result