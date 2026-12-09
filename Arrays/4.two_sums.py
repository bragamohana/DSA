# 1. Two Sum
# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.

# You may assume that each input would have exactly one solution, and you may not use the same element twice.

# You can return the answer in any order.


# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:

# Input: nums = [3,3], target = 6
# Output: [0,1]


# Constraints:

# 2 <= nums.length <= 104
# -109 <= nums[i] <= 109
# -109 <= target <= 109
# Only one valid answer exists.

# import time


# o(n^2) solution 

# text = input("enter numbers with space:")
# nums = []
# for x in text.split():
#     nums.append(int(x))
# print(nums)

# target = int(input("enter target value"))

# output_list=[]

# square_start = time.time()
# for i in range(len(nums)):
#     if target-nums[i] in nums:
#         second_index = nums.index(target-nums[i], i+1)
#         output_list.extend([i,second_index])
#         break

# square_end = (time.time()- square_start)
# print(output_list, "\n time exexuted {}".format(square_end))


# o(n) solution using hash map 

# text = input("enter the numbers with space")
# nums = []
# for x in text.split():
#     nums.append(int(x))
# print(nums)

# target = int(input("enter target number"))

# one_start = time.time()
# store_hash = {}

# for pos, x in enumerate(nums):
#     difference = target - x
#     if difference in store_hash:
#          print([store_hash.get(difference), pos])
#          break
#     store_hash[x]=pos
# print ("\n time executed", time.time()-one_start)

# using class in solution\
class solution:
    def __init__(self, input_list, target):
        self.input_list = input_list
        self.target = target
    def solve(self):
      hash_table = {}
      for pos, value in enumerate(self.input_list):
        difference=self.target-value
        if difference in hash_table.keys():
            return[pos, hash_table[difference]]
        hash_table[value]=pos

test_1 = solution([3, 2, 4, 7, 8], 6).solve()
test_2 = solution([3,3], 6).solve()
test_3 = solution([2,7,11,15], 9).solve()

print("test_1_sol", test_1, "test_2_sol", test_2, "test_3_sol", test_3)