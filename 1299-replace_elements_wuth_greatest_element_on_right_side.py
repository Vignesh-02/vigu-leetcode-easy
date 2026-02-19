# replace elements with greatest element on right side

# 17, 18, 5, 4, 6, 1 - Input Array
# 18, 6, 6, 6, 1, -1 - Output Array

# Replace last element with -1 as there are no further elements on its right side


# if there are n elements, a[i] = max(a[i+1:n])
# new[0] = max(arr[1], new[1])
# new[5] = -1
# new [4] = max(arr[4],-1)
# nwe

# new[n] = -1
# new[n-1] = max(arr[n-1],arr[n]) 

# Time Complexity - O(n)
# Space Complexity - O(n)

class Solution:
    def ans(self, arr):
        n = len(arr)
        out=[0,0,0,0,0,0]
        out[n-1] = -1
        out[n-2] = max(arr[n-1],-1)
        n = n-3
        print(n)
        while n >= 0:
            out[n] = max(arr[n+1], out[n+1])
            n = n -1
        return out

arr = [17,18,5,4,6,1]
s = Solution()
val = s.ans(arr)
print("OUtput is ", val)

# Better solution

# Time Complexity - o(n) 
# Space Complexity - O(1)

class Solution1:
    def ans(self,arr):
        rightMax = -1

        for i in range(len(arr)-1, -1, -1):
            newMax = max(rightMax, arr[i])
            arr[i] = rightMax
            rightMax = newMax
        return arr

arr = [17,18,5,4,6,1]
s1 = Solution1()
val = s1.ans(arr)
print(val)