#  2,1,5,3 target = 4

# naive solution 1



class Solution1:
    def twoSum(self,nums,target):
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]

arr = [2,1,5,3]
s1 = Solution1()
print(s1.twoSum(arr,4))

# solution 2

# time O(n)p
# space O(n)

class Solution2:
    def twoSum(self,nums,target):
        map = {}
        for i,n in enumerate(nums):
            print(i,n)
            diff = target - n
            # This checks whether diff is one of the keys in map
            if diff in map:
                return [map[diff],i]
            map[n]=i
            # returns the indexes of the elements which make the two sum


# arr = [3,5,1,7]
# s2 = Solution2()
# print(s2.twoSum(arr,4))

# map1= { 4 : 'henlo', 5 : 'woah'}
# if 'henlo' in map1:
#     print(True)
# else:
#     print(False)

class Solution3:
    def twoSum(self, nums, target):
        store = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in store:
                return [store[diff], i]
            store[nums[i]] = i
# This is the data we get before we search the last value
# { 2: 0, 1: 1, 5: 2}
# WE store keys as numbers of the nums,and values as their indices 

# For the last value 3, we already have the diff(4-3 = 1) in the store,
# so we return i which is 3 and store[diff] which is 1. 

s3 = Solution3()
print(s3.twoSum([2,1,5,3],4))
