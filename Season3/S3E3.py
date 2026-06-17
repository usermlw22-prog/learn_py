#赋值运算

#赋值的过程是从右往左的
a=1+1#这个是1+1给a赋值
print(a)

#链式赋值
a=b=c=20
print(a,b,c,id(a),id(b),id(c))

#参数赋值
a=20
a+=1#a=a+1
print(a)
a-=1#a=a-1
print(a)
a*=2#a=a*2
print(a)
a/=3#a=a/3
print(a)
a//=2#a=a//2
print(a)
a%=2#a=a%2
print(a)

#解包赋值
a,b,c=1,2,3
#注意⚠️，解包赋值前后量的数量必须相同，否则会报错
print(a,b,c)
#根据解包赋值可推出交换两个变量的值的写法
a,b=1,2
print("brfore exchange",a,b)
a,b=b,a
print("after exchange",a,b)