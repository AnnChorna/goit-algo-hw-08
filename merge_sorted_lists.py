import heapq


def merge_k_lists(list_of_lists):
    merged_list = []
    for lst in list_of_lists:
        merged_list.extend(lst)

    heapq.heapify(merged_list)
    return [heapq.heappop(merged_list) for _ in range(len(merged_list))]


lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
merged_list = merge_k_lists(lists)
print("Sorted list:", merged_list)
