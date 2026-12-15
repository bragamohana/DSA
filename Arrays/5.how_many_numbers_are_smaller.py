# 1365. How Many Numbers Are Smaller Than the Current Number
# Given the array nums, for each nums[i] find out how many numbers in the array are smaller than it. That is, for each nums[i] you have to count the number of valid j's such that j != i and nums[j] < nums[i].
# Return the answer in an array.
# Example 1:

# Input: nums = [8,1,2,2,3]
# Output: [4,0,1,1,3]
# Explanation: 
# For nums[0]=8 there exist four smaller numbers than it (1, 2, 2 and 3). 
# For nums[1]=1 does not exist any smaller number than it.
# For nums[2]=2 there exist one smaller number than it (1). 
# For nums[3]=2 there exist one smaller number than it (1). 
# For nums[4]=3 there exist three smaller numbers than it (1, 2 and 2).
# Example 2:

# Input: nums = [6,5,4,8]
# Output: [2,1,0,3]
# Example 3:

# Input: nums = [7,7,7,7]
# Output: [0,0,0,0]
 

# Constraints:

# 2 <= nums.length <= 500
# 0 <= nums[i] <= 100



import sys; print(sys.version)
# class solution o(nlog(n))

class solution:
    def __init__ (self, input_list):
        self.input_list = input_list
        sorted_list = sorted(self.input_list)
        self.d = {}
        for pos, value in enumerate(sorted_list):
            if value not in self.d:
                self.d[value]=pos
        
    def output(self):
        output_list = []
        for x in self.input_list:
            output_list.append(self.d[x])
        return output_list

nums = [8,1,2,2,3]
nums1 = [7,7,7,7]
nums2 = [6,5,4,8]
        
print(solution(nums).output())
print(solution(nums1).output())
print(solution(nums2).output())


# o(n) solution 
class Solution:
    def __init__ (self, input_list):
        self.input_list = input_list
        self.count=[0]*102 #since 0 <= nums[i] <= 100
        for num in self.input_list:
            self.count[num+1]+=1
        
    def output(self) -> list[int]:
        for x in range(1,len(self.count)):
            self.count[x] += self.count[x-1]
        return [self.count[num] for num in self.input_list]

nums = [8,1,2,2,3]
nums1 = [7,7,7,7]
nums2 = [6,5,4,8]
        
print(Solution(nums).output())
print(Solution(nums1).output())
print(Solution(nums2).output())

# you are saving the values in +1 place because when updating the original place the old value is not lost.