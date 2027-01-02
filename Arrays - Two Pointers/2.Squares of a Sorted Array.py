# 977. Squares of a Sorted Array
# https://leetcode.com/problems/squares-of-a-sorted-array/description/
# Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

# Example 1:

# Input: nums = [-4,-1,0,3,10]
# Output: [0,1,9,16,100]
# Explanation: After squaring, the array becomes [16,1,0,9,100].
# After sorting, it becomes [0,1,9,16,100].
# Example 2:

# Input: nums = [-7,-3,2,3,11]
# Output: [4,9,9,49,121]
 
# Constraints:

# 1 <= nums.length <= 104
# -104 <= nums[i] <= 104
# nums is sorted in non-decreasing order.

# Follow up: Squaring each element and sorting the new array is very trivial, could you find an O(n) solution using a different approach?


nums = [-4,-1,0,3,10]
nums1 = [-7,-3,2,3,11]


# def square_sorted(list):

#     for j in range(len(list)):
#         list[j] = list[j]**2

#     list.sort()

#     return list

# print(square_sorted(nums), square_sorted(nums1))


# using class
# class Solution:
#    def sorted(self, list):
#         for j in range(len(list)):
#             list[j] = list[j]**2
        
#         list.sort()
        
#         return list

# s = solution()
# print(s.sorted([[-4, -1, 0, 3, 10]]), s.sorted([[-7, -3, 2, 3, 11]]))

# o(n) solution
# reverse square and merge
# first split the list at the first non negative integer, the rever the negartive numbers lista nd make it postive and then merge both the lists..


# def solution(nums):
#     # edge cases 
#     if not nums:
#         return nums

#     if nums[0]>=0:
#         return [num**2 for num in nums]

#     # split list and reverse negative ones 
#     for i, x in enumerate(nums):
#         if x>=0:
#             a=[num*-1 for num in nums[:i][::-1]]
#             b=nums[i:]
#             break


#     # joining both
    
#     def joined(a,b):
#         ret = []
#         len_a, len_b = 0,0
#         while len_a < len(a) and len_b < len(b):
#             # print(len_a, len_b)
#             if a[len_a]>b[len_b]:
#                 ret.append(b[len_b])
#                 len_b +=1
#             else:
#                 ret.append(a[len_a])
#                 len_a +=1

#         if len_a<len(a):
#             ret.extend(a[len_a:])
#         else:
#             ret.extend(b[len_b:])
#         return [num**2 for num in ret]
    
#     return joined(a,b)


# print(solution(nums))
# print(solution(nums1))





# absolute and merge using deque
from collections import deque

def Solution(nums):
    q = deque()
    l = 0
    r = len(nums)-1

    while l<=r:
        if abs(nums[l])>abs(nums[r]):
            q.appendleft(nums[l]**2)
            l+=1
        else:
            q.appendleft(nums[r]**2)
            r-=1
    
    return list(q)

print(Solution(nums))
print(Solution(nums1))


