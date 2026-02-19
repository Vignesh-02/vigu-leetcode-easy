
# this principle is used in quicksort too

# inp - [1,0,2,0,3]
# out - [1,2,3,0,0]

# time - O(n)
# space - O(1)

class Solution:
    def move_zeroes(self, nums):
        # we modify in place
        l = 0
        for r in range(len(nums)):
            if nums[r]:  # if nums[r] != 0
                # we swap the numbers
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
        return nums