# we use max heap 
# O(nlogn) is the overall time complexity

# python does not have a max heap
# we simulate a max heap using a min heap

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            # first = -8
            # second = -7
            if second >  first:
                # this will push the -ve value
                heapq.heappush(stones, first - second)

        # if there are no stones left, we add 0 to take care of that edge case
        stones.append(0)
        return abs(stones[0])