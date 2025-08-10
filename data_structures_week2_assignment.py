# Created an empty list
my_list = []

# append items to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("List after appending items:", my_list)

# insert at index 2
my_list.insert(2, 15)
print("List after inserting 15 at index 2:", my_list)

# Task 4: Extend my_list with another list: [50, 60, 70].
my_list.extend([50, 60, 70])
print("List after extending with [50, 60, 70]:", my_list)

# Task 5: Remove the last element from my_list.
my_list.pop()
print("List after removing the last element:", my_list)

# Task 6: Sort my_list in ascending order.
my_list.sort()
print("List after sorting in ascending order:", my_list)

# Task 7: Find and print the index of the value 30 in my_list.
index_30 = my_list.index(30)
print("Index of the value 30 in my_list:", index_30)