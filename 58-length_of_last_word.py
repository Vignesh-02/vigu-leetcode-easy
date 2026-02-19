

# Time complexity - O(n)
# Space Complexity - O(1)

class Solution:
    def length_of_last_word(self, s):
        i, length = len(s) - 1, 0

        while s[i] == " ":
            i -= 1
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1 
        return length

s = Solution()
val = s.length_of_last_word(" hello from the other sides  ")
print(val)


# Time Complexity O(n)
# class Solution:
#     def lengthOfLastWord(self, s: str) -> int:
#         words =s.split() //splits based on whitespace
#         return len(output[-1])