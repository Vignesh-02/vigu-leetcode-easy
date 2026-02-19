# return the number of unique values in sorted array
# and the sorted output array without the duplicates
# the values after the sorted k values do not matter


# we use 2 pointers. left and right

# Time complexity - O(n)
# Space complexity - O(1)

class Solution:
    def removeDuplicates(self, nums):
        l = 1

        for r in range(1, len(nums)):
            print(l)
            if nums[r] != nums[r-1]:
                nums[l] = nums[r]
                l += 1
                
        return l                

s = Solution()
val = s.removeDuplicates([1,1,3,4,4,4,5,6,6])
print(val)
# 1 3 4 5 6 


# l returns the imdex after which    