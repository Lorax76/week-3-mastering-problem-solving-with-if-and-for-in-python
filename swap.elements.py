# Example 11: Swap Two Elements in a List

my_list = [23, 65, 19, 90]
pos1 = 1
pos2 = 3

# Convert to 0-based index
i = pos1 - 1
j = pos2 - 1

# Swap
my_list[i], my_list[j] = my_list[j], my_list[i]

print(my_list)


my_list = [1, 2, 3, 4, 5]
pos1 = 2
pos2 = 5

i = pos1 - 1
j = pos2 - 1

my_list[i], my_list[j] = my_list[j], my_list[i]

print(my_list)
