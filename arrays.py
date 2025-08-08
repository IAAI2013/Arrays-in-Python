import array as arr

my_array = arr.array('i', [1, 2, 3, 3, 4, 5])
print("Original array:", str(my_array))
print("Number of occurrences of 3:", str(my_array.count(3)))

my_array.reverse()
print("After reversing the array:", str(my_array))