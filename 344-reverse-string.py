
# Using 2 pointers
# time: O(n)
# space: O(1)
class Solution1:
    def reverse_string(self, s: List[str]) -> None:
        # Modify in place
        l,r = 0, len(s) -1
        while l < r:
            s[l], s[r] = s[r], s[l]
            l,r = l+1,r-1 

# Using stack
# time: O(n)j
# space: O(n)
class Solution2:
    def reverse_string(self, s: List[str]) -> None:
        # Modify in place
        stack = []
        for c in s:
            stack.append(c)
        i=0
        while stack:
            s[i] = stack.pop()
            i=i+1

# using recursion
# time: O(n)
# space: O(n)
class Solution3:
    def reverse_string(self, s: List[str]) -> None:
        # Modify in place
        
        def reverse(l,r):
            if l<r:
                s[l], s[r] = s[r], s[l]
                reverse(l+1, r-1)                
        reverse(0, len(s)-1) 