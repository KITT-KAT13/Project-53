# Input two sets
set1 = set(input("Enter elements of first set separated by space: ").split())
set2 = set(input("Enter elements of second set separated by space: ").split())

# Find symmetric difference
symmetric_diff = set1.symmetric_difference(set2)

# Display result
print("Symmetric Difference:", symmetric_diff)
