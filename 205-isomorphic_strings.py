# two strings s and t are isomorphic if the characters in s 
# can be replaced to get t.

# eg. input s = "egg" t = "add"
# output: true

# eg. input s = "foo" t = "bar"
# output: false

# we will be using a hashmap

# time complexity - O(n)
# space complexity - O(n)

class Solution:
    def isIsomorphic(self, s, t):
        mapST, mapTS = {}, {}

# can be written as for c1, c2 in zip(s,t):
        for i in range(len(s)):
            c1, c2 = s[i], t[i]
        
        #  foo bar
        #  {f: b, o: a,}
        # if c1 is key in map ST and c2 is key in map TS
            if ((c1 in mapST and mapST[c1] != c2) or 
                (c2 in mapTS and mapTS[c2] != c1)): 
                # second condition is when it is bar foo 
                return False

            mapST[c1] = c2
            mapTS[c2] = c1

        return True

s = Solution()
val = s.isIsomorphic('val','bar')
print(val)
