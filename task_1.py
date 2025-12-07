import heapq

cables = [5, 1, 6, 11, 9, 15, 21, 8, 13, 4]


def merge_cables_ordering(cables_list):
    if not cables_list:
        return 0
    ordering = []

    h = [el for el in cables_list]
    heapq.heapify(h)

    for _ in range(len(cables_list)):
        ordering.append(heapq.heappop(h))

    return ordering


print('Cables:', cables)
print('Merged cable ordering:', merge_cables_ordering(cables))
