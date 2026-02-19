

# time - O(n)

def arrangeCoins(n: int) -> int:
    # Initialize row number
    row = 1
    
    # Continue subtracting coins for each row
    while n >= row:
        n -= row
        row += 1
        
    # The number of full rows is row - 1
    return row - 1




# Solution 2 using lesser time
#  Time - O(logn)


class Solution:
    def arrangeCoins(self, n: int) -> int:
        l, r = 1, n
        res = 0
        while l<=r:
            mid = (l+r)//2
            coins = mid * (mid+1)/2
            if coins > n:
                r = mid - 1
            else:
                l = mid + 1
                res =  mid
                                # res = max(res,mid) is even better

        return res