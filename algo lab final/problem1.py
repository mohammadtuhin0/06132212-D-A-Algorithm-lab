def insertion(arr):
    shift_count = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            shift_count += 1
        arr[j + 1] = key

    return arr, shift_count

n = int(input())
arr = list(map(int, input().split()))
sorted_arr, shift_count = insertion(arr)
print(f"Insertion Sort: {sorted_arr}")
print(f"Total Shift: {shift_count}")
