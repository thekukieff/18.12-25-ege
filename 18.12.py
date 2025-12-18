def P(x):
    if x < 2 or x%2==0: return x == 2
    d = 3
    while d*d <= x and x%d > 0: d+=2
    return d*d > x

def Proiz(arr):
    temp = 1
    for x in arr:
        temp*=x
    return temp//max(arr)

def dev(x):
    d = set()
    for i in range(1,int(x**0.5)+1):
        if x%i == 0: d.add(i);d.add(x//i)
    return sorted(d)
# count = 0
# pr = []
# arr = []
# for x in range(174457,174506):
#     if len(dev(x)) == 4: arr.append(dev(x));pr.append(Proiz(dev(x)))
# print(*sorted(arr))
# print(pr)

# arr = []
#
# for x in range(286564, 287271):
#     if len(dev(x)) == 112: print(x, dev(x))

# for x in range(2,10001):
#     if sum(dev(x))-x == x:print(x,len(dev(x))-1)

# for x in range(3532000,3532161):
#     if P(x): print( x)
#
# for x in range(164700,164753):
#     if len(dev(x)) == 6: print(*dev(x)[-2:])

def Del(arr):
    temp = 0
    for x in arr:
        if x%2 ==0: temp+=1
    if temp == 4: return True
    return False



for x in range(190201,190261):
    if Del(dev(x)):
        print(dev(x))