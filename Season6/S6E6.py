#像列表中添加元素
lst=[]

#append方法，向列表末尾追加一个元素
lst.append("mama")
print(lst)

#extend方法，像列表末尾追加至少一个元素
a=(1,2,3)#元组或列表都可以
lst.append(a)
print(lst)
lst.extend(a)
print(lst)
#append是将a作为一个东西追加进去，extend可以把a的值挨个加入lst

#insert方法，向列表任意位置添加一个元素insert(position,value)
lst2=[1,2,3,4,5]
lst2.insert(1,"mama")
print(lst2)

#切片操作，在任意位置添加n个元素
b=(3434,555,47)
lst2[1:3]=b
print(lst2)
#切片操作实际上是删除切出来的元素用新的列表/元组替代

#这写操作都不会改变列表的id值，即内存地址
