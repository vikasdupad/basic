#this is a very basic practice file, to understand how github and git are connected with each other..

a = [54,76,23,88,354,887,24]
b = sorted(a)
print(b)
b.reverse()
print(b)
print(a.count(10))

n = []
i = 0
for i in range(1,11):
    n.insert(i,i*i)
print(n)
print("\nTuple concepts;")
t = (10,20,30,40,50)
print(t[2])
print(t[4])
print(t[1:4:2])
a = list(t)
print(a)
a.append(54)
a.insert(2,89)
a.pop(5)
a.remove(20)
print(a)
a.sort()
b = tuple(a)
print(b)
print("\nSets concepts;")
s = {10,20,30,40,50}
print(s)
s.add(48)
print(s)
s.remove(10)
print(s)
s.discard(45)
print(s)
s.pop()
print(s)
a = list(s)
print(a)
b = set(a)
print(b)