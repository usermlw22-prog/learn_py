#range函数

a=range(0,18,2)
#在一个range函数中括号内(起，终，步长)
#且range括号内起点和终点遵循左闭右开

#第一种创建方式，括号内只有一种参数
a=range(10)#默认从0开始，到这个指定数字结束
print(a)#只会输出range(10)，因为range函数是一个迭代器对象
print(list(a))#这样可以输出range给赋值到变量的值

#第二种 两种参数
a=range(1,10)#指定的是开头和结尾
print(list(a))

#第三种 三种参数
a=range(2,9,2)
print(list(a))

#可以用in和not in判断指定的整数在不在序列中
print(3 in range(10))
print(4 not in range(10))