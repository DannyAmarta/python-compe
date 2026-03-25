# Write a Python program to find strings in a given list starting with a given prefix.
# Input:
# [( ca,('cat', 'car', 'fear', 'center'))]
# Output:
# ['cat', 'car']
# Input:
# [(do,('cat', 'dog', 'shatter', 'donut', 'at', 'todo'))]
# Output:
# ['dog', 'donut']

# Input = ['cat', 'car', 'fear', 'center']
Input = ['cat', 'dog', 'shatter', 'donut', 'at', 'todo']
prefix = 'do'
Output = []
for i in Input:
    if i.startswith(prefix):
        Output.append(i)
print("Output: ", Output)