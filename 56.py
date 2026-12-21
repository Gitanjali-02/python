def duplicateZeros(arr):
    l1 = []

    for i in arr:
        l1.append(i)

        if i == 0:
            l1.append(0)

    return l1[:len(arr)]


# Test cases
print(duplicateZeros([1, 0, 2, 3, 0, 4, 5]))
print(duplicateZeros([1, 2, 3]))
print(duplicateZeros([0, 0, 0]))
print(duplicateZeros([1, 0, 3]))
print(duplicateZeros([0]))