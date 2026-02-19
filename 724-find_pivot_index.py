
# -ve numbers are allowed

# return the left most pivot index

# tim3 - O(n)
# space - O(1)



class Solution:
    def find_pivot_index(self, nums):
        total = sum(nums) # O(n)

        leftSum = 0
        for i in range(len(sum)):
            rightSum = total - nums[i] - leftSum
            if leftSum == rightSum:
                return i
            leftSum += nums[i]
        return -1

class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        # Iterate over each index in the array
        for i in range(len(nums)):
            # Calculate left sum: sum of elements before index i
            lsum = sum(nums[:i])
            
            # Calculate right sum: sum of elements after index i
            rsum = sum(nums[i+1:])
            
            # Check if left sum equals right sum
            if lsum == rsum:
                return i
        
        # If no pivot index found, return -1
        return -1




s = Solution()
val = s.find_pivot_index([1,7,3,6,5,6])
print(val)