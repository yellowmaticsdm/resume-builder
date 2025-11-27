def binary_search(arr, target):
    if not arr or target < arr[0] or target > arr[-1]:
        return -1
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] == target: return mid
        elif arr[mid] < target: low = mid + 1
        else: high = mid - 1
    return -1
