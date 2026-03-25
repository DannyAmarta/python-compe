# Write a Python program to find a list of integers containing exactly four distinct values,
# such that no integer repeats twice consecutively among the first twenty entries.
# Input:
# [1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]
# Output:
# True
# Input:
# [1, 2, 3, 3, 1, 2, 3, 3, 1, 2, 3, 3, 1, 2, 3, 3]
# Output:
# False
# Input:
# [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
# Output:
# False
def check(Input):
    values = set(Input)
    if len(values) == 4:
        for i in range(len(Input)-1):
            if Input[i] == Input[i+1]:
                return False
        return True
    return False
Input = [1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3, 1, 2, 3]
print("Output: ", check(Input))
