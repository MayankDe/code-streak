def bubble_sort(arr):
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


def bubble_sort_optimized(arr):
    n = len(arr)

    while n > 0:
        last_swap = 0

        for i in range(1, n):
            if arr[i-1] > arr[i]:
                arr[i-1], arr[i] = arr[i], arr[i-1]
                last_swap = i
                print(i)
        n = last_swap
        print(n,'last swap')

    return arr


arr = [1,55,32,66,44,85,99,33,22,5,6,5,8,8,22,12,221,220]
print(bubble_sort_optimized(arr))


res = bubble_sort(arr)
print(res)