# the majority element is the element that appears more than (n/2) times

# input nums: [3,2,3]
# output: 3

# any hashmpa operation is O(1)

# Time - O(n)
#  Space - O(n)

class Solution:
    def majorityElement(self, nums):
        count = {}
        res, maxCount = 0,0

        for n in nums:
            count[n] = 1 + count.get(n, 0)
            res = n if count[n] > maxCount else res
            maxCount = max(count[n], maxCount)
        return res




#  boyer-moore algo without hashmap

# Time - O(n)
#  Space - O(1)
 
#   [1,2,1,2,3,2,3]
class Solution1:
    def majorityElement(self, nums):
        res,count = 0,0

        for n in nums:
            if count == 0:
                res = n
            count += (1 if n == res  else -1)
            print('the count is ',count,res)

        return res

s1 = Solution1()
val = s1.majorityElement([1,2,2,1,2,3,2,3,2,2])
print(val)
