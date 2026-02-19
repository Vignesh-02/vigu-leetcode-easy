

# T O(log n)
# S O(n)

class Solution:


    def binary_search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1

# mid = l + ((r-l)//2)
        while l<=r:
            mid=(l+r)//2
            if target < nums[mid]:
                r = mid - 1
            elif target > nums[mid]:
                l = mid + 1
            elif target == num:
                return mid
        return -1