# 121. Best Time to Buy and Sell Stock
# https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
# You are given an array prices where prices[i] is the price of a given stock on the ith day.
# You want to maximize your profit by choosing a single day to buy one stock and choosing a different day in the future to sell that stock.
# Return the maximum profit you can achieve from this transaction. If you cannot achieve any profit, return 0.

# Example 1:

# Input: prices = [7,1,5,3,6,4]
# Output: 5
# Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), profit = 6-1 = 5.
# Note that buying on day 2 and selling on day 1 is not allowed because you must buy before you sell.
# Example 2:

# Input: prices = [7,6,4,3,1]
# Output: 0
# Explanation: In this case, no transactions are done and the max profit = 0.


# Constraints:

# 1 <= prices.length <= 105
# 0 <= prices[i] <= 104

# my solution 
prices = [7,1,5,3,6,4]
prices1 = [7,6,4,3,1]

# def solution(prices):
#     diff = 0
#     lowest = prices[0]
#     for i in range(len(prices)-1):
#         if prices[i+1] < lowest or prices[i] > lowest:
#             lowest =  prices[i+1]
#             continue
#         for j in range(i+1,len(prices)):
#             diff = max(prices[j]-prices[i], diff)

#     return diff

# print(solution(prices), solution(prices1))

# print(range(5,6))

# o(n) solution using while
def solution(prices):
    l,r = 0,1
    diff = 0
    while r != len(prices):
        if prices[r]>prices[l]:
            diff = max(prices[r]-prices[l], diff)
        else:
            l=r
        r+=1
    return diff

# if b>a and a>c then b>c and there is a restriction that time is passing only on the right side... so we just need difference of lowest to next highest, if next one is also lowest 
# ex 7,3,5,6,1,4,2  a = 3, b = 5/6, c=1 ofc b>c so no need to check in betweens... 
print(solution(prices), solution(prices1))