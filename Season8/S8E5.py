#创建集合

#法一 直接花括号
s={1,2,3,4,"haha"}
print(s,type(s))

#法二 使用set()函数

s1=set(range(0,6))
s2=set((1,2,3))
s3=set([1,2,3])
s4=set({1,2,3})
s5=set({1:"haha",2:"gaga"})#字典只保留key
s6=set("python")

print(s1,type(s1))
print(s2,type(s2))
print(s3,type(s3))
print(s4,type(s4))
print(s5,type(s5))
print(s6,type(s6))

#定义空集合
s7={}#这样是默认为字典
print(s7,type(s7))
s8=set()
print(s8,type(s8))