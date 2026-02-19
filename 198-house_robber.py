# intro to dynamic programming

# [1,2,3,1]
# We can't rob two houses adjacent to each other

# the recurrence relation looks like
# rob = max(arr[0] + rob[2:n], rob[1:n])


# time complexity - O(n)



class Solution1:
    def rob(self,nums):
        rob1, rob2 = 0,0

        # [rob1, rob2, n, n+1, ...]
        for n in nums:
 
            temp = max(n + rob1,rob2)
            # Here rob1 is prev max
            rob1=rob2
            # and rob 2 is current max
            rob2=temp

        return rob2     

arr = [2,1,5,3,4,2,6,3,1,3]
s1 = Solution1()
print(s1.rob(arr))

# we are comparing the max of elements chosen until the n elemnt,and elements 
# chosen including the n

# 1st pass 
# n = 2
# rob1 = 0 , rob2 = 0
#  temp = max(2+0,0) = 2
# rob1=0
# rob2 = 2

# 2nd pass
# n = 1
# rob1 = 0 , rob2 = 2
#  temp = max(1+0,2) = 2
# rob1 = 2
# rob2 = 2

# 3rd pass
# n = 5
# rob1 = 2 , rob2 = 2
#  temp = max(5+2,2) = 7
# rob1 = 2
# rob2 = 7

# 4th pass
# n = 3
# rob1 = 2 , rob2 = 7
#  temp = max(3+2,7) = 7
# rob1 = 7
# rob2 = 7

# 5th pass
# n = 4
# rob1 = 7 , rob2 = 7
#  temp = max(4+7,7) = 11
# rob1 = 7
# rob2 = 11




# recursion
# is this correct??
# class Solution2:
# def robb(nums,rob1,rob2,i):
#     print(rob1,rob2)
#     # print(i,len(nums)-1)
#     if(i==len(nums)):
#         print(rob2)
#         return rob2
#     maximum = max(nums[i]+rob1,rob2)  
#     return robb(nums,rob2,maximum,i+1)

# arr = [2,1,5,3,4,2,6,3,1,3]
# ans = robb(arr,0,0,0)
# print(ans)