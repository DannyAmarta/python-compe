# Write a Python program to find a list of integers with exactly two occurrences of nineteen and at least three occurrences of five. Return True otherwise False.
# Input:
# [19, 19, 15, 5, 3, 5, 5, 2]
# Output:
# True
# Input:
# [19, 15, 15, 5, 3, 3, 5, 2]
# Output:
# False
# Input:
# [19, 19, 5, 5, 5, 5, 5]
# Output:
# True
def check_prerequisite(input):
    if input.count(19) == 2 and input.count(5) >= 3:
        return True
    return  False
    # return input.count(19) == 2 and input.count(5) >= 3
input = [19, 19, 5, 5, 5, 5, 5]
print(check_prerequisite(input))


