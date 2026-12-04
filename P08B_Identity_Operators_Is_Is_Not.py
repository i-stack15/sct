"""Required packages: None (Python standard library only)."""

integer_value = 5
float_value = 5.2

print("type(integer_value) is int:", type(integer_value) is int)
print("type(float_value) is not int:", type(float_value) is not int)

first_list = [1, 2, 3]
second_list = first_list
third_list = [1, 2, 3]

print("first_list is second_list:", first_list is second_list)
print("first_list is not third_list:", first_list is not third_list)

"""Description: Demonstrates Python identity operators by comparing object identity and data types."""
