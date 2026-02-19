# implement strStr()
#  return the index of the first occurence of needle in haystack,
# or -1 if needle is not part of haystack

# time - O(n*m)
# space - O(1)

class Solution:
    def strStr(self, haystack, needle):
        if needle == "":
            return 0
        for i in range(len(haystack) + 1 - len(needle)):
            # for j in range(len(needle)):
            #     if haystack[i+j] != needle[j]:
            #         break
            #     if j == len(needle) - 1:
            #         return i
            if haystack[i: i+len(needle)] == needle:
                return i
        return -1


# using kmp
# Knuth–Morris–Pratt KMP - Find the Index of the First Occurrence in a String -
# time - O(n + m)
# space - O(m)


# longest prefix suffix


class Solution1:
    def strStr(self, haystack, needle):
        if needle == "":
            return 0
        for i in range(len(haystack) + 1 - len(needle)):
            # for j in range(len(needle)):
            #     if haystack[i+j] != needle[j]:
            #         break
            #     if j == len(needle) - 1:
            #         return i
            if haystack[i: i+len(needle)] == needle:
                return i
        return -1

# do kmp later