#集合间关系

#判断集合是否相等
s={1,2,3}
s1={1,2,3,4}
print(s==s1)
print(s!=s1)

#判断一个集合是否是另一个集合的子集
print(s.issubset(s1))

#判断一个集合是否是另一个集合的超集
print(s.issuperset(s1))

#两个集合是否有交集
print(s.isdisjoint(s1))#有交集为false