def bubble_sort(arr):
    n = len(arr)

    for i in range(0, n - 1):
        
     for j in range(0, n - i - 1):
                
      if arr[j] > arr[j - 1]:

        arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr          

data_angka = [23,19,50,12,18]
print("list Angka:", data_angka)
hasil = bubble_sort(data_angka)

print("list angka terturut dengan buble sort:", bubble_sort(data_angka))
print("list angka terturut dengan bubble sort:", hasil)