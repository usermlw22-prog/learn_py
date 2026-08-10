#元组的性质

#列表和字典是可变序列,修改内容时内存地址不改变
lst=[]
print(lst,id(lst))
lst.append(0)
print(lst,id(lst))

#元组和字符串是不可变序列,修改内容后内存地址会发生改变
a="str"
print(a,id(a))
a+="ing"
print(a,id(a))
