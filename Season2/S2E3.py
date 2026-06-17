#变量stuff

a=1
b="mama"
print(a,b)
print(str(a)+"\n"+b)

#每一个量都有自己独特的标识(id,内存地址)，类型(type),值

#查询内存地址可以使用
print(id(a))
#查询类型可以使用
print(type(a))
#查询值直接打印就行
print(a)

#变量的多次赋值
o=333
print(o,id(o))
o="mama"
print(o)
#即新赋值会旧赋值覆盖掉