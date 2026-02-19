# Naive approach which is o(n2) requires two for loops 
# for i and j from start and rear

# input array is sorted
# return answer acc. to  1 based indices
#  O(n) tinme complexity 
class Solution1:
    def twoSum(self,nums,target):
        l=0
        r=len(nums)-1

        while l<r:
            currSum = nums[l] + nums[r]
            
            if currSum > target: 
                r-=1
            elif currSum < target:
                l+=1
            else:
                return [l+1,r+1]
        return


# sorted array is given as input
arr = [1,4,5,78,90]
s1 = Solution1()
print(s1.twoSum(arr,94))

class Solution2:
    def twoSum(self,nums,target):
        map = {}
        for i,n in enumerate(nums):
            diff = target - n
            # This checks whether diff is one of the keys in map
            if diff in map:
                return [map[diff],i]
            map[n]=i
            # returns the indexes of the elements which make the two sum


arr = [1,4,5,78,90]
s2 = Solution2()
print(s2.twoSum(arr,94))
