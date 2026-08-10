lst=[1,2,3,4,5]

#获取对应元素的索引可以使用index方法
print(lst.index(2))

#但是如果列表中的元素有重复
lst=[1,2,3,4,1]
print(lst.index(1))#只会返回索引较前的元素的索引

#若查询的元素在列表中不存在
#print(lst.index("py"))
#会报错：ValueError

#index方法支持自定义查询范围
lst=["aaa",1,2,"ee","aaa"]
print(lst.index("aaa"))
print(lst.index("aaa",2,5))#自定义的范围也是左闭右开
