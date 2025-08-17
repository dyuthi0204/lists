a = ["dog", "cat", "eye", "racecar", 121, 85648]
def match(words):
    count = 0
    b = []
    for i in words:
        if len[i] > 1 and i[0] == i[-1]:
            count += 1
            b.append(i)
    print(b)
    return count
c = match(a)
print(c)