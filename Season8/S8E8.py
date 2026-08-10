#集合的数学操作

s1={1,2,3,4,5}
s2={4,5,6,7,8}

#交集
print(s1.intersection(s2))
print(s1&s2)

print(s1,s2)

#并集
print(s1.union(s2))
print(s1 | s2)

print(s1,s2)

#差集
print(s1.difference(s2))
print(s2.difference(s1))
print(s1-s2)

print(s1,s2)

#对称差集
print(s1.symmetric_difference(s2))
print(s1 ^ s2)