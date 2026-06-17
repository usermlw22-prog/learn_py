#数据类型
#int:整数 float:浮点数 str:字符串 bool:布尔数(True,False)

#int(integer)类型 可以表示正数，负数，0
#默认十进制
#二进制需要加0b
#八进制需要加0o
#十六进制需要加0x
a=1
b=2
c=333
print(type(a),type(b),type(c))
#十进制输出
print(3)
#八进制输出
print(0o17)
#二进制输出
print(0b10100011010111010)
#十六进制
print(0x62e8)


#float浮点类型
lzq=1.1
gzz=2.2
zyc=2.1
print(type(lzq))
#由于电脑的计算是二进制计算的，所以会有误差
print(lzq+gzz)#不等于2.3！！？
#但不是所有浮点值都有偏差
print(lzq+zyc)
#ino order to figure out this problem,we can use ths decimal module
from decimal import Decimal
print(Decimal("1.1")+Decimal("2.2"))
#刚才的精度问题出在a=1.1时a已经为一个不准确的近似值，所以使用decimal的时候要传入str形式的“1.1”而非1.1或a


#boolean布尔类型
#bool类型中只有True和False
#True表示真 False表示假
#在python中True和False可以转化为整数
qqq=True
www=False
print(type(qqq),type(www))
#bool作为数字
print(qqq+1,www+1)


#string字符串类型
#可以使用单引号和双引号和三引号
#单双引号作用一样，但三引号(三个单或双引号均可)可以跨行
rick="Wubba Lubba Dub Dub!"
morty='Jesus Christ!'
cat16='''miao
miao'''
catjf="""wang
wang"""
print(rick,type(rick))
print(morty,type(morty))
print(cat16,type(cat16))
print(catjf,type(cat16))
