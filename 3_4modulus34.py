# Integer Greater Than 444^444 and Mod 34
# Write a Python program that accepts an integer and determines whether it is greater than 4^4 and which is 4 mod 34.
# Input:
# 922
# Output:
# True
#
# Input:
# 914
# Output:
# False
#
# Input:
# 854
# Output:
# True
#
# Input:
# 854
# Output:
# True
def check_validation(Input):
    if Input > (4*4*4*4):
        return Input % 34 == 4
    return False
Input  = int(input("Input: "))
print("Output:", check_validation(Input))
