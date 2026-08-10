#元组我也不知道有什么用的小特性

'''元组中储存的是对象的引用
元组中的对象引用无法改变
但如果储存了可变对象可以改变数据
'''
a="haha"
t=(a,1,2)
print(t,type(t))

lst=[1,2,3]
t1=(1,lst,a,"mama")
print(t1,type(t1))
print(t1[0],type(t1[0]))
print(t1[1],type(t1[1]))
print(t1[2],type(t1[2]))
t1[1].insert(1,"haha")

print(t1,type(t1))