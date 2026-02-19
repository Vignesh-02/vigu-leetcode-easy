

# time - O(n)
# space - O(1) no extra data structures


class Solution:
    def findDisappearedNums(self,nums):
        for n in nums:
            i = abs(n) - 1
            nums[i] = -1 * abs(nums[i])
            # convert all those numbers into negative

        res = []
        # The numbers which are positive
        for i, n in enumerate(nums):
            if n > 0:
                res.append(i + 1)
        return res
    
s = Solution()
val = s.findDisappearedNums([5,6,3,7,1,2,3])
print(val)

# [5,6,3,7,1,2,3] - Initially 

# [5, 6, 3, 7, -1, 2, 3]
# [5, 6, 3, 7, -1, -2, 3]
# [5, 6, -3, 7, -1, -2, 3]
# [5, 6, -3, 7, -1, -2, -3]
# [-5, 6, -3, 7, -1, -2, -3]
# [-5, -6, -3, 7, -1, -2, -3]
# [-5, -6, -3, 7, -1, -2, -3]

class Solution2:
    def findDisappearedNums(self,nums):
        return list(set(range(1,len(nums)+1)) - set(nums))

s = Solution()
val = s.findDisappearedNums([5,6,3,7,1,2,3])
print(val)