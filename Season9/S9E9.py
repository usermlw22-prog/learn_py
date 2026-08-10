#格式化字符串

#法一 %占位
# %做占位符 %s string %i/%d integer %f float
print("我叫%s，今年%i岁了" % ("mama",18))

#法二 format方法
print("我叫{0},我今年{2}岁，{0}是哈哈哈哈".format("mama",10,1))

#法三 f-string
name="张三"
age=19
print("我是{name},今年{age}岁了")


print()

#三种方法可指定宽度和精度
print("iii%10d" % (100))#指定字符串宽度  当指定宽度小于字符串原本宽度的时候会返回原字符串
print("ss%.3f" % (3.1415926))#四舍五入保留三位小数
print("ddd%10.4f" % (3.14159))#同时指定宽度和精度

print()

print("qoqdoj{0:5},efef{1:.3}deefes{1:10.2}".format(1,2.1231223134,"mm"))
print("qoqdoj{0:5d},efef{1:.3f}deefes{1:10.2f}".format(1,2.1231223134,"mm"))
#每次要手动指出索引或者使用自动索引依次遍历后面的的值，且两种不能混用

print()

print(f"shihs{age:10.3f}")