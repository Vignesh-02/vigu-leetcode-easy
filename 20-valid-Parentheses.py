# Input: s = "()[]{}"
# Output: true

# WE use a hash map to store the matches {} [] ()
 
# Time complexity O(n)
# Space complexity O(n)

# class Solution:
#     def valid_Parentheses(self,s):
#         st = stack
#         for i in range(s):
#             if s[i] == "(" or "[" or "{":
#                 st.push(s[i])
#             if s[i+1] == "}"  or "}" or "}":
#                 st.pop(s[i])

#         if stack.isEmpty():
#             return True
#         else:
#             return False

# {}{[]

class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        closeToOpen = { ")": "(", "]": "[", "}": "{" }

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        if not stack: # if stack is empty
            return True
        else:
            return False

test = "{}{[]}"
s = Solution() 
print(s.isValid(test))


class Solution2:
    def isValid2(self,s) -> bool:
        stack = []
        closeToOpen = { ')': '(', ']': '[', '{': '}'}

        for c in closeToOpen:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else: 
                stack.append(c)
        if not stack:
            return True
        else:
            return False