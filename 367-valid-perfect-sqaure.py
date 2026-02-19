

class Solution:

    # O(n) Solution
    def isPerfectSquare(self, num: int) -> bool:
        i = 1
        while i*i <= num:
            if i*i == num:
                return True
            i += 1
        return False
    
    

    def isPerfectSquare(self, num: int) -> bool:
        l, r = 1, num
        while l <= r:
            mid=(l+r)//2
            if mid*mid > num:
                l=l+1
            elif mid*mid < 1:
                r=r-1
            else:
                return True
        return False


