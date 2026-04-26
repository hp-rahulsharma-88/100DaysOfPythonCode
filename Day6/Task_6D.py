# An empty list
empty_list = []

# A list with items
fruits = ["apple", "banana", "cherry"]

# A list with mixed data types
mixed_list = [1, "hello", 3.14, True]

first_fruit = fruits[0]  # Accesses the first item ('apple')
last_fruit = fruits[-1]  # Accesses the last item using negative indexing ('cherry')

fruits[1] = "blueberry" # Replaces "banana" with "blueberry"
# fruits is now ["apple", "blueberry", "cherry"]

# .append(item): Adds a single item to the end.
# .extend(iterable): Adds elements from another list (or any iterable).
# .insert(index, item): Adds an item at a specific position.
# .remove(item): Removes the first occurrence of a specified value.
# .pop(index): Removes and returns the item at a given position (or the last item if no index is given).
# del list[index]: Deletes the item at a specific index.

# Method 	Description
# append()	Adds an item to the end of the list.
# sort()	Sorts the list in place.
# reverse()	Reverses the order of the list in place.
# len()	(Built-in function) Returns the number of items in the list.
# index()	Returns the index of the first occurrence of a value.
# count()	Returns the number of times a value appears in the list.
# clear()	Removes all elements from the list.