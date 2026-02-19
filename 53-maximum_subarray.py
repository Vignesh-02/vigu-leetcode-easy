#  obvious solution is O(n3) having 3 loops from i: 0 to n-1, 
# j : i to n-1 and k : i to j (for computing the sum)
# this solution has time complexity O(n3)

# eg arr = [-2,1,-3,4,-1,2,1,-5,4]
# ans is 6(4,-1,2,1)


# another solution to have 2 loops i and j and we can have a variable
# currSum which stores the sum of the elements we have traversed till now
# this solution has time complexity O(n2)


# remove negative prefix
# sliding window problem 
# time complexity is O(n)



class Solution1:
    def maxSubArray  (self,nums):
        maxSub = nums[0]
        currSum = 0

        for n in nums:
            if currSum < 0:
                currSum = 0
            currSum = currSum + n
            maxSub =  max(maxSub,currSum)
        return maxSub
       


# sorted array is given as input
arr = [1,4,-35,8,-17,6,-3,4,9,-3]
s1 = Solution1()
print(s1.maxSubArray(arr))


class Solution(object):
   def maxSubArray(self, nums):
      """
      :type nums: List[int]
      :rtype: int
      """
      dp = [0 for i in range(len(nums))]
      for i in range(1,len(nums)):
         dp[i] = max(dp[i-1]+nums[i],nums[i])
      #print(dp)
      return max(dp)
nums = [-2,1,-3,7,-2,2,1,-5,4]
ob1 = Solution()
print(ob1.maxSubArray(nums))
