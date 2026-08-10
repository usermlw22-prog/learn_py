#列表中删除元素

lst=[1,3,4,"mama","yali"]

#remove方法
#remove后面接需要删除元素的值
#一次只删除一个元素，重复元素删除索引更小的，元素不存在报错valueerror
lst.remove(1)
lst.remove("mama")
print(lst)


lst=[1,3,4,"mama","yali"]
#pop方法
#用来删除指定索引的元素
#一次删一个，不指定索引就删除列表最后一个元素
lst.pop()
lst.pop(0)
lst.pop(1)
print(lst)

#切片删除
#使切出来的部分等于一个空列表
lst=[1,3,4,"mama","yali"]
lst[0:2]=[]
print(lst)

#clear方法
lst.clear()
print(lst)

#del删除列表
del lst 
print(lst)