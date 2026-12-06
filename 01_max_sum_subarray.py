def max_sum_subarray(arr, k):
    if arr == [] or k <= 0 or k > len(arr):
        return -float('inf')
    
    n = len(arr)
    arr_pr = [0] * (n + 1)
    for i in range(n):
        arr_pr[i + 1] = arr_pr[i] + arr[i]
        
    maxi = -float('inf')
    for i in range(n - k + 1):
        sum = arr_pr[i + k] - arr_pr[i]
        if sum > maxi:
            maxi = sum

    return maxi

# Оптимизация подсчета сумм: построили массив префиксых сумм (i-ый элемент = сумма исходного массива до i-го элемента включительно)
# Проходимся по массиву префиксых сумм. Сумма подмассива длины k = сумма m элементов - сумма m-k элементов для m из отрезка [k, n]
# Таким образом сложность падает с O(N*k) до O(N)
