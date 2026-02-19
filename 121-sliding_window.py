# best time to buy and sell stock

# buy low and sell high
# use two pointer
#  left pointer starts on day1
# right profit starts on day2 
# left pointer is the day we buy
# right pointer is the day we sell

# if buying value i.e l of next is smaller, we move l
# calculate profit at each point

# memory : O(1)
# Time : O(n)

class Solution2:
    def maxProfit(self, prices):
        l,r = 0,1
        maxProfit = 0

        while r < len(prices):
            if prices[l] < prices[r]:
                profit = prices[r] - prices[l]
                maxProfit = max(maxProfit, profit)
            else:
                l=r
            r=r+1
        return maxProfit




# class Solution1:
#     def maxProfit(self,prices):
#         l,r= 0,1
#         maxProfit = 0

#         while r< len(prices):
#             # check if profiable
#             if prices[l] < prices[r]:
#                 profit = prices[r] - prices[l]
#                 maxProfit = max(maxProfit,profit)
#             else:
#                 l=r
#             r=r+1
#         return maxProfit

# arr = [3,5,1,7]
# s1 = Solution1()
# print(s1.maxProfit(arr))



