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