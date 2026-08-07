import array as arr

li = arr.array("i", [0, 1, 1, 0, 1, 1, 1, 0, 0])

def counts(arr):
    maxc = 0
    count = 0
    for n in arr:
        if n == 1:
            count += 1
            maxc = max(maxc, count)
        else:
            count = 0
    return maxc

print(counts(li))