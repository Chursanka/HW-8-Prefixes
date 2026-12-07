def max_len_01_subarray(arr):
    if arr == []:
        return 0
    
    n = len(arr)
    arr_pr = [0] * (n + 1)
    for i in range(n):
        if arr[i] == 0:
            arr_pr[i + 1] = arr_pr[i] - 1
        else:
            arr_pr[i + 1] = arr_pr[i] + 1
            
    maxi = 0
    
    sums = {0 : 0} # ключ - сумма, значение - ее индекс (если таких сумм было несколько, сохраняем индекс первой)
    
    for r in range(1, n + 1):
        c_sum = arr_pr[r]
        if c_sum in sums:
            len_s = r - sums[c_sum]
            if len_s > maxi:
                maxi = len_s
        else:
            sums[c_sum] = r
            
    return maxi
