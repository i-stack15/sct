
first_list = [1, 2, 3, 4, 5]
second_list = [6, 7, 8, 9]

test_value = int(input("Enter a number to search in the first list: "))

print("\nFirst list:", first_list)
print("Second list:", second_list)

print(f"\n{test_value} in first_list:", test_value in first_list)
print(f"{test_value} not in first_list:", test_value not in first_list)

common = any(item in second_list for item in first_list)

print("Lists have at least one common member:", common)

# Description: Demonstrates membership operators
# (in and not in) and checks common elements between lists.
