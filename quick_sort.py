def quick_sort(unsorted):
    if len(unsorted) <= 1:
        return unsorted

    pivot = unsorted[0]
    lesser = [num for num in unsorted if num < pivot]
    equals = [num for num in unsorted if num == pivot]
    greater = [num for num in unsorted if num > pivot]

    sorted_lesser = quick_sort(lesser)  
    sorted_greater = quick_sort(greater)

    sorted_list = [*sorted_lesser, *equals, *sorted_greater]

    return sorted_list
    


print(quick_sort([13, 6, 23, 5, 13, 2, 15, 33]))