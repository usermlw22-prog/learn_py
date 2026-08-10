#列表元素的排序

lst=[3,1,2,4,5]

#sort方法
lst.sort()
print(lst)
#传入reverse参数可使sort改为降序排列,不传入默认为False，即升序排列
lst.sort(reverse=True)
print(lst)

#sorted函数
a=sorted(lst)
print(a)
a=sorted(lst,reverse=True)
print(a)