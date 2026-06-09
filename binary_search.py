def binary_search(arr, item):
    min_i = 0
    max_i = len(arr) - 1
    while min_i <= max_i:
        mid = (min_i + max_i) // 2
        if arr[mid] < item:
            min_i = mid + 1
        elif arr[mid] > item:
            max_i = mid - 1
        else:
            return mid
    return 'This number is not in the list'

list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]

print(binary_search(list, 19))