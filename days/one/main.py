import heapq

with open("../../inputs/one/input.txt", "r", encoding="utf-8") as file:
    count = {} # key: count
    for line in file:
        # convert line to number.
        num_id = int(line.strip())
        if num_id not in count:
            count[num_id] = 1
        else:
            count[num_id] += 1

    # use min_heap to keep track of the three minimums.
    heap = []
    for key in count:
        if len(heap) < 3:
            heapq.heappush(heap, (-count[key], key))
        else:
            max_count, max_key = heap[0]
            if count[key] < -max_count:
                heapq.heappop(heap)
                heapq.heappush(heap, (-count[key], key))

    product = 1
    for tup in heap:
        product *= tup[1]

    print(heap)
    print(product)

