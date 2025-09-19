# DIFFICULTY: INTERMEDIATE
# STATUS: BUGGY

def binary_search(arr, target):
    """Binary search implementation with off-by-one errors."""
    left = 0
    right = len(arr)  # Bug 1: Should be len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid  # Bug 2: Should be mid + 1
        else:
            right = mid - 1

    return -1

# Test cases
arr = [1, 3, 5, 7, 9, 11, 13]
print(binary_search(arr, 7))   # Should return 3
print(binary_search(arr, 1))   # Should return 0
print(binary_search(arr, 13))  # Should return 6
print(binary_search(arr, 4))   # Should return -1