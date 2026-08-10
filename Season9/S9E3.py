#字符串的对齐操作

a="aaa"
lst=[1,2,3]

#⚠️以下的方法除了zfill意外以外都可以传入两个参数，第一个是字符串更改后实际长度，第二个是填充符（填充符是长度为1的string）

print(a.center(4,"x"))  #居中对齐
print(a.ljust(8,"."))   #左对齐，字符串在左边
print(a.rjust(8,"0"))   #右对齐
print(a.zfill(8))       #像字符串左边填充0

#若指定长度小于字符串原本长度则会原封不动返回字符串
print(a.zfill(2))

#注意，对于字符串来说，使用方法对其进行操作后，由于其为不可变类型所以会返回一个新的字符串，而非像可变类型列表一样能直接进行修改

#对列表
lst.pop(1)
print(lst)

#对字符串
a=a.zfill(8)  #因为zfill对a进行了操作，所以a.zfill返回了一个新的值，重新赋给a
print(a)

#zfill(n)和rjust(n,"0")的区别
#二者区别在于前者是专为数字设计，后者则是普适性的，差别在有+或-的时候才能看出来
num="-1111"
num1="+1111"
print(num.zfill(8),num1.zfill(8))
print(num.rjust(8,"0"),num1.rjust(8,"0"))
#zfill会把0填充在正负号之后，而rjust是直接填充
