# Write a Python program to check whether the given strings are palindromes or not. Return True otherwise False.
# Input:
# ['palindrome', 'madamimadam', '', 'foo', 'eyes']
# Output:
# [False, True, True, False, False]

Input = ['palindrome', 'madamimadam', '', 'foo', 'eyes']
Output = []
for i in Input:
    temp = i[::-1]
    if temp == i:
        Output.append(True)
    else:
        Output.append(False)
print("Output", Output)