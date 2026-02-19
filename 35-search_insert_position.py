

# This is a O(n) time complexity solution

class Solution:
    def search_insert_position(self, arr, target):
        for j in range(len(arr)):
            if target <= arr[j]: 
                return j
        return len(arr)

# class Solution1:
#     def searchInsert(self, nums: List[int], target: int) -> int:
#         for i in range(len(nums)):
#             if target <= nums[i]:
#                 return i
#             if target > nums[i] and i == len(nums)-1:
#                 return i+1





s = Solution()
val = s.search_insert_position([1,3,5,6],12)
print(val)     


# time complexity - O(logn)

class Solution2:
    def search_insert_position(self,nums,target):
        l, r = 0, len(nums) - 1

        while l<=r:
            mid = (l+r)//2

            if target == nums[mid]:
                return mid
            
            if target > nums[mid]:
                l = mid + 1
            else:
                r = mid -1
        
        # This will take care of edge casesj 
        return l 

#  a better solution would be to implement binary search as it has 
# binary search has time complexity of O(n)



# class Solution:
#     def searchInsert(self, nums: List[int], target: int) -> int:
#         for i in range(len(nums)):
#             if nums[i] == target:
#                 return i
#         for i in range(len(nums)):
#             if i < len(nums) - 1 and target > nums[i] and target < nums[i+1]:
#                 return i+1
#             if target > nums[i] and i == len(nums) -1:
#                 return i+1
            

