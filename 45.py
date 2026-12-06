
# Find the second largest element in a list

arr = [10, 25, 8, 45, 30]

largest = second = float('-inf')

for num in arr:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

if second == float('-inf'):
    print("Second largest element does not exist")
else:
    print("Second largest element:", second)

# Time Complexity: O(n)
# Space Complexity: O(1)
