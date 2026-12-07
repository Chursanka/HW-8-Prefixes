def rotate_ind (arr, arr_rot):
    if arr == []:
        return 0
    
    mini = arr[0]
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (right - left) // 2
        if arr_rot[mid] == mini:
            return mid
        if arr_rot[mid] > mini:
            left = mid - 1
        else:
            right = mid + 1

    return 0
  
# Бинарный поиск
