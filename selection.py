def Selection(arr):
    for i in range(len(arr)):
        var = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[var]:
                var = j  
        arr[i], arr[var] = arr[var], arr[i]
    return arr
numbers = [88, 56, 18, 33, 24]
sorted_numbers = Selection(numbers)
print("Numbers after order : "  , sorted_numbers)
