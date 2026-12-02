# x = [1,2,3,4,5,1,2]
# if len(set(x)) != len(x):
#     print("Duplicates found")
# else:
#     print("No duplicates found")




class Solution:
    def checkDuplicate(self, nums):
        if len(nums) != len(set(nums)):
            return "Duplicate present"
        else:
            return "No duplicate"


sol = Solution()                          # make the object
print(sol.checkDuplicate([1, 2, 3, 1]))   # Duplicate present
print(sol.checkDuplicate([1, 2, 3, 4]))   # No duplicate