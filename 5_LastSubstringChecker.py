# Write a Python program to check the nth-1 string is a proper substring of the nth string in a given list of strings.
# Input:
# ['a', 'abb', 'sfs', 'oo', 'de', 'sfde']
# Output:
# True
# Input:
# ['a', 'abb', 'sfs', 'oo', 'ee', 'sfde']
# Output:
# False
# Input:
# ['a', 'abb', 'sad', 'ooaaesdfe', 'sfsdfde', 'sfsd', 'sfsdf', 'qwrew']
# Output:
# False
# Input:
# ['a', 'abb', 'sad', 'ooaaesdfe', 'sfsdfde', 'sfsd', 'sfsdf', 'qwsfsdfrew']
# Output:
# True

def check(Input):
    return Input[len(Input)-2] in Input[len(Input)-1] and Input[len(Input)-2] != Input[len(Input)-1]
Input = ['a', 'abb', 'sad', 'ooaaesdfe', 'sfsdfde', 'sfsd', 'sfsdf', 'qwsfsdfrew']
print("Output:", check(Input))
