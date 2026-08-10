#元组的创建方式

#法一 使用小括号
a=(1,2,"py")
print(a,type(a))

#法二 省略小括号
a=2,3,"haha"
print(a,type(a))

a="py",  #元组中一个元素就不能省略逗号
print(a,type(a))

a=("py",)
print(a,type(a))

#法三 使用内置函数tuple()
c=tuple((1,2))
print(c,type(c))

#创建空列表，字典，元组

lst=[]
lst1=list()

dic={}
dict1=dict()

tupl=()
tuple1=tuple()

print(lst,lst1)
print(dic,dict1)
print(tupl,tuple1)

