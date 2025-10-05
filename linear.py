def linear_search(arr, target):
    print("\n--- Linear Search Process ---")
    for i in range(len(arr)):
        print(f"Checking index {i}: {arr[i]}")
        if arr[i] == target:
            print(f"Element found at index {i}")
            return i
    print("Element not found!")
    return -1
arr = [int(x) for x in input("Enter elements: ").split()]
target = int(input("Enter element to search: "))
linear_search(arr, target)
