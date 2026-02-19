#  nlogn would be the time complexity
# if we do squares first and then sort them


# time - O(n)
# space - O(n)

# take absolute values
class Solution:
    def squares_of_a_sorted_array(self, nums):
        res = []
        l, r = 0, len(nums) - 1
        while l <= r:
            if nums[r] * nums[r] > nums[l] * nums[l]:
                res.append(nums[r] * nums[r])
                r = r - 1
            else:
                res.append(nums[l] * nums[l])
                l = l + 1
                
        return res[::-1] #reverse


s = Solution()
val = s.squares_of_a_sorted_array([-12,-4,-3,2,5,10])
print(val)

# Output: [4, 9, 16, 25, 100, 144]