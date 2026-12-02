import heapq

# creating a map for keeping the frequency of the elements
count_map = {}

with open("test_part02.txt", "r") as file:
    for line in file:
        item = line.strip()  # .strip() removes the trailing newline characters
        count_map[item] = 1 + count_map.get(item, 0)


"""
    Part 1
"""
max_heap = []

for key, freq in count_map.items():
    heapq.heappush(max_heap, (-freq, key))

res = 1
for i in range(min(3, len(max_heap))):
    freq, key = heapq.heappop(max_heap)
    res *= int(key)

print(res)

"""
    Part 2
"""
# pushing into the min heap
min_heap = []
for key, freq in count_map.items():
    heapq.heappush(min_heap, (freq, key))

ans_list = []
ans = 1
for i in range(min(3, len(min_heap))):
    freq, key = heapq.heappop(min_heap)
    ans_list.append(key)
    ans *= int(key)
print(ans)
print(ans_list)
