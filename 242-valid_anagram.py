# valid anagram

# Qn. Given two strings s and t, return true if t is an anagram of s,
# and false otherwise.

# s='anagram' t='naagram' returns true

# solution 1 

from collections import Counter


class Solution1:
    def isAnagram(self,s,t) -> bool:
        if len(s) != len(t):
            return False
        countS, countT = {}, {}

        for i in range(len(s)):
            # countS[s[i]] = 1 + countS[s[i]]
            # This will give error in Python if s[i] doesn't exist
            # To avoid this problem, we do it the following way

            # We can use get with hashmaps
            countS[s[i]] = 1 + countS.get(s[i],0)
            countT[t[i]] = 1 + countT.get(t[i],0)
        for c in countS:
            if countS[c] != countT.get(c,0):
                return False
        return True

s1 = Solution1()
print(s1.isAnagram("wow","oww"))

# solution 2

# Counter is an inbuilt hash map which counts the no.of each character automatically

class Solution2:
    def isAnagram(self,s,t):
       return Counter(s) == Counter(t)
 
s2 = Solution2()
print(s2.isAnagram("wow","oww"))

# Both of these solutions take O(n) or O(s+t) time complexity
# O(s+t) is also the space complexity


# solution 3 (O(nlogn)) time complexity and O(n) space complexity

# inbuilt sorting takes less time and space
 
class Solution3:
    def isAnagram(self,s,t):
       return sorted(s) == sorted(t)
 
s3 = Solution3()
print(s3.isAnagram("wow","oww"))

class Solution4:
    def isAnagram(self, s1, s2):
        if len(s1) != len(s2):
            return False
        
        a={}

        for i in range(len(s1)):
            a[s1[i]] = a.get(s1[i],0) + 1

        for m in s2:
            a[m] = a.get(m,0) - 1
            print(a[m])
        for c in a:
            if a[c] != 0:
                return False 
        return True

s4 = Solution4()
print(s4.isAnagram('malayalam', 'yalammala'))
