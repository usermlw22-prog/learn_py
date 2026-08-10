#集合的增删改操作

s={1,2,3,4,5}

#集合元素的判断操作
print(1 in s)
print(44 not in s)

#集合元素的增加操作

#使用add，一次只添加一个元素
s.add(11)
print(s)

#使用update，一次最少添加一个元素
s.update({111,222})#update中是列表元组或集合都可以
print(s)
s.update(("mama","haha"))
s.update(["111"])
print(s)

#集合元素的删除操作
s.pop()
s.remove(4)
s.discard(99)
#discard和remove的区别在于如果要删除的元素不存在，那么remove会报错2️⃣discard不会报错
print(s)

#清空集合
s.clear()
print(s)