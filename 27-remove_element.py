
# time complexity: O(1)
# space complexity: O(1)

# k will tell us how many elements are not the target element
class Solution:
    def remove_element(self,nums,val):
        k = 0

        for i in range(len(nums)):
            if nums[i] != val:
                # parition
                nums[k] = nums[i]
                k += 1
        return k

# Another solution

        # while val in nums:
        #             nums.remove(val)
        # return len(nums)

s = Solution()
val = s.remove_element([0,1,2,3,4,2,5],2)
print(val)