from collections import Counter


# time - O(n)
# space - O(n)

class Solution:
    def max_number_of_balloons(self,text):
        countText = Counter(text)
        balloon = Counter("balloon")
        # balloon = {'b':1,'a':1,l:2, 'o':2, 'n':1}
        res = len(text)
        for c in balloon:
            res = min(res, countText[c] // balloon[c])
        return res


s = Solution()
val = s.max_number_of_balloons('balloonia')
print(val)