a = [8, 4, 5, 3, 7]
sum = 0
for i in a:
    sum = sum+i
print(sum)
l = len(a)
average = sum/l
print(average)

a.sort()
print(a[0])
print(a[-1])