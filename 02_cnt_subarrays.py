def cnt_subarray(arr, target):
    if arr == []:
        return 0
    
    n = len(arr)
    arr_pr = [0] * (n + 1)
    for i in range(n):
        arr_pr[i + 1] = arr_pr[i] + arr[i]

    cnt = 0
    sums = {0 : 1}
    for r in range(1, n + 1):
        c_sum = arr_pr[r]
        need = c_sum - target
        if need in sums:
            cnt += sums[need]
        if c_sum not in sums:
            sums[c_sum] = 1
        else:
            sums[c_sum] += 1

    return cnt

# Сложность: 
# Создание префиксных сумм = O(N); Проход по префиксным суммам = O(N)
# Итог: O(N)
