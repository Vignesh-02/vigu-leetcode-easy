# 0 - empty
#  1 - flower can be placed

#  [1,0,0,0,1]
# [0,0,1] - imp edge case

# You can't put a flower near 1

# time complexity - O(n)
# space complexity - O(1)

#  n is the number of flowers to be planted

# This was a tricky one! 
# Instead of adding 0s in beginning and the end, We can just use a ternary statement like:
# prev = i == 0 ? 0 : flowerbed[i-1];
# next = i == len(flowerbed)-1 ? 0 : flowerbed[i+1]
# And if both are 0, we can place 1.



class Solution:
    def canPlaceFlowers(self, flowerbed, n):
        f = [0] + flowerbed + [0]

        for i in range(1, len(f) - 1):
            if f[i-1] == 0 and f[i + 1] == 0 and f[i+1] == 0:
                f[i] = 1
                n = n - 1
        return n <= 0

        # empty = 0 if flowerbed[0] else 1
        # for f in flowerbed:
        #     if f:
        #         n -= int((empty - 1) / 2)
        # n -= int((empty - 1) / 2): Subtract the number of flowers that can be
        #  planted between the previous empty plot and the current plot (given by (empty - 1) / 2) from the total number of flowers n.        
        #           empty = 0
        #     else: 
        #         empty += 1
        
        # n -= (empty) // 2
        # return n <= 0
        # n -= (empty) // 2: After the loop ends, subtract the number of flowers that can be planted 
        # between the last empty plot and the end of the flowerbed (given by (empty) // 2) from the total number of flowers n.
            # when it is 1 0 0 in the end