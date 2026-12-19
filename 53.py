def duplicateZeros(arr):
    l1 = []

    for i in range(len(arr)):
        l1.append(arr[i])

        if arr[i] == 0:
            l1.append(0)

    return l1[:len(arr)]


arr = [1, 0, 2, 3, 0, 4, 5]
print(duplicateZeros(arr))