
# Time Complexity - O(n)
# Space Complexity - O(n)

class Solution:
    def isPalindrome(self, s):
        newStr = ""

        for c in s:
            # if c is alphanumeric
            if c.isalnum():
                newStr += c.lower()
        return newStr == newStr[::-1]
# newStr[::-1] does a reverse of the string


s = Solution()
val = s.isPalindrome("malaya !  lam")
print(val)

# Time Complexity - O(n)
# Space Complexity - O(1)

class Solution1:
    
    def alphaNum(self, c):
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))

    def isPalindrome(self, s):

        l, r = 0, len(s) - 1

        while l <= r:
            # if l or r is a spacee or a punctuation mark, skip it
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while r> l  and not self.alphaNum(s[r]):
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            l, r = l+1, r-1
        return True

s1 = Solution1()
val = s1.isPalindrome("malaya !  lam")
print(val)
 