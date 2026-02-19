

# time - O(n)
# space - O(n)

class Solution:
    def single_number(self, nums):
        duplicates = {}
        for i in nums:
            if i in duplicates:
                duplicates[i] += 1
            else:
                duplicates[i] = 1
        print(duplicates)
        for num, count in duplicates.items():
            if count == 1:
                return num


# updated solution using just 1 for loop

#  time - O(n)
# space - O(k) where k is the number of unique elements

class Solution1:
    def single_number(self, nums):
        duplicates = {}
        for i in nums:
            if i in duplicates:
                duplicates[i] += 1
            else:
                duplicates[i] = 1
            
            if duplicates[i] > 1:
                del duplicates[i]

        return list(duplicates.keys())[0]


# we want a solution with linear time complexity
# we can use XOR
#  XOR is 0 0 = 0 , 1 1 = 0,  0 1 = 1, 1 0 = 1
#  doing XOR of a number with 0 wil give you the same number

class Solution2:
    def single_number(self, nums):
        res = 0
        for n in nums:
            res = n ^ res
        return res


# ^ is the symbol for xor

s = Solution2()
val = s.single_number([1,2,2,1,3,3,5])
print(val)        
    

