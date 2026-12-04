class Solution:
    def longestSubarray(self, nums: List[int], limit: int) -> int:

        N = len(nums)

        if N==0:
            return 0

        l = 0
        length = 0
        min_heap = []
        max_heap = []

        for r, v in enumerate(nums):
            heapq.heappush(min_heap, (v, r))
            heapq.heappush_max(max_heap, (v, r))

            while max_heap[0][0] - min_heap[0][0] > limit:
                l += 1
                while max_heap and max_heap[0][1] < l:
                    heapq.heappop_max(max_heap)
                while min_heap and min_heap[0][1] < l:
                    heapq.heappop(min_heap)
            
            length = max(length, r - l + 1)
            
        return length