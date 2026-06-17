#比较运算符，比较运算符结果为bool类型
# >,<,==,<=,>=,!=
a,b=1,2
print(a>b)
print(a<b)
print(a==b)
print(a<=b)
print(a>=b)
print(a!=b)

'''
  =是赋值运算符，==为比较运算符
  一个变量的组成成分：id，type，value
  那么==比的是值还是内存地址id？
  == 比的是值
  is 比的是id
'''
#对于不可变序列字符串和元组：
a,b=10,10
print(a==b)
print(a is b)
#对于可变序列列表等
a=[1,2,3]
b=[1,2,3]
print(a==b)
print(a is b)