def merge_sort(contact_list):
    if len(contact_list) <=1:
        return contact_list
    
    mid = len(contact_list) // 2

    left_half = contact_list[:mid]
    right_half = contact_list[mid:]

    left_half = merge_sort(left_half)
    right_half = merge_sort(right_half)

    return merge(left_half, right_half)

def merge(left, right):
    sorted_list = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_list.append(left[i])
            i += 1
        else:
            sorted_list.append(right[j])
            j += 1
    while i < len(left):
        sorted_list.append(left[i])
        i += 1
    while j < len(right):
        sorted_list.append(right[j])
        j += 1
    return sorted_list

    
#beginning of binary search algorithm
def binary_search(contact_list, target):

    low = 0
    high = len(contact_list) - 1

    while low <= high:
        mid = (low + high) // 2

        if contact_list[mid] == target:
            return contact_list[mid]
        elif contact_list[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return None