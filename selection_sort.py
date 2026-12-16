# This algorithm works by repeatedly finding the smallest element from the unsorted portion of the list and swapping it with the first unsorted element. It begins by selecting the minimum value in the entire list and swapping it with the first element. Then it moves to the second position, finds the smallest value in the remaining unsorted elements, and swaps it with the second element. This process continues, moving through the list one element at a time, until the entire list is sorted.

# Selection sort results in a quadratic time complexity in the best, average, and worst case scenarios. The space complexity will be constant O(1) because the sorting is done in place and a constant amount of memory is being used regardless of the size of the list.

# Objective: Fulfill the user stories below and get all the tests to pass to complete the lab.

# User Stories:

# You should define a function named selection_sort.
# Your selection_sort function should have one parameter that represents the list of items.
# Your selection_sort function should take a list and sort the items in place from smallest to largest.
# Your selection_sort function should modify the input list in-place, and return it once it's sorted.
# Your selection_sort function should follow the selection sort algorithm, swapping the smallest element from the unsorted portion of the list with the first unsorted element.
# Your selection_sort function should not perform unnecessary swaps when the smallest element is already in the correct position.
# Your selection_sort function should not use either the built-in sort() method or sorted() function.

def selection_sort(array):
    curr_index = 0
    
    while curr_index < len(array):
        smaller = curr_index
        for index, num in enumerate(array[curr_index:], start=curr_index):
            if num < array[smaller]:
                smaller = index

        if array[curr_index] != array[smaller]:
            [array[curr_index], array[smaller]] = [array[smaller], array[curr_index]]
        
        curr_index += 1

    return array

print(selection_sort([13, 6, 23, 5, 13, 2, 15, 33]))