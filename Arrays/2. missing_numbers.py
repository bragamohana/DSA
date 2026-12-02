# given an array of n distinct numbers in the range [0,n]... return only number in the range that is missing from the array... use sum of tha numbers in the array technique
text = input("Enter numbers: ")
nums = []
for piece in text.split():
    nums.append(int(piece))
print(nums)

# nums = list(map(int, input("Enter numbers: ").split()))
# print(nums)

miss_num = sum(range(0,len(nums)+1))-sum(nums)
print(miss_num)



# given an array nums of n integers where nums[i] is in range [1,n], return an array of all inetegrers in the range [1,n] that do not appear in nums
text = input("Enter numbers: ")
nums_1 = []
for piece in text.split():
    nums_1.append(int(piece))
print(nums_1)
miss_num_list = []

for i in range(1,len(nums_1)+1):
    if i not in set(nums_1):
        miss_num_list.append(i)

print(miss_num_list)