def selection_sort(lst, n):
    for i in range(n):
        mini = i
        for j in range(i+1, n):
            
            if lst[mini] > lst[j]:
                mini = j 
        lst[i], lst[mini] = lst[mini], lst[i]
       
    return lst

lst = [3 ,1 ,4,5]
n = len(lst)
res = selection_sort(lst, n)
print(res)
    