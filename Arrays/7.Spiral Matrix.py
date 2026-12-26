# 54. Spiral Matrix
# https://leetcode.com/problems/spiral-matrix/description/

# Given an m x n matrix, return all elements of the matrix in spiral order.
 
# Example 1:

# Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
# Output: [1,2,3,6,9,8,7,4,5]
# Example 2:


# Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
# Output: [1,2,3,4,8,12,11,10,9,5,6,7]
 

# Constraints:

# m == matrix.length
# n == matrix[i].length
# 1 <= m, n <= 10
# -100 <= matrix[i][j] <= 100

# solution

# def spiral(spi_matrix:list[list[int]])->list[int]: 
#     res = []
#     def mat_len():
#         if len(spi_matrix) == 0:
#             return True

#     # pop from the list which are done, and if the matrix becomes empty return result
#     # 1) first non empty list order wise print, append it to the res list, and pop it from the main "matrix" and remove any empty lists from the main matrix
#     while True:
#         res.extend(spi_matrix[0])
#         spi_matrix.pop(0)
#         if mat_len(): return res


#     # 2) append all the last numbers from the remaining lists, from starting to end order to res, pop it from the main matrix, remove any empty lists from the main matrix

#         for x in range(len(spi_matrix)):
#             res.append(spi_matrix[x][-1])
#             spi_matrix[x].pop(-1)
#         # for x in spi_matrix[::-1]:
#             # res.append(x[-1])
#             # x.pop(-1)


#         if mat_len(): return res

#     # 3) append all the numbers from the last list of the matrix in the reverse order, pop it from the main matrix, remove any empty lists from the main matrix
#         res.extend(spi_matrix[-1][::-1])
#         # for x in range(len(spi_matrix[-1])-1, -1, -1):
#         #     res.append(spi_matrix[-1, x])
#         spi_matrix.pop(-1)
#         if mat_len(): return res

#     # 4)append all the first numbers from the remaining lists from last to first, pop it from the main matrix, remove any empty lists from the main matrix
#         for x in spi_matrix[::-1]:
#             res.append(x[0])
#             x.pop(0)
#         if mat_len(): return res

# result = spiral([[1,2,3,4,5], [6,7,8,9,10], [11,12,13,14,15], [16,17,18,19,20]])
# print(result)


# a more cleaner version
def spiralorder(matrix):
    ret = []
    print (matrix)
    while matrix:
        # 1)
        ret += matrix.pop(0)
        # 2)
        if matrix and matrix[0]:
            for row in matrix:
                ret.append(row.pop())
        # 3)
        if matrix:
            ret += (matrix.pop()[::-1])

        # 4)
        if matrix and matrix[0]:
            for row in matrix[::-1]:
                ret.append(row.pop(0))

    return ret

result = spiralorder([[1,2,3,4,5], [6,7,8,9,10], [11,12,13,14,15], [16,17,18,19,20]])
print(result)