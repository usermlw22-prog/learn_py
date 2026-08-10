#try...expect处理异常

try:
    a=int(input("请输入第一个数字"))
    b=int(input("请输入第二个数字"))
    result=a/b

except ValueError:
    print("只能输入字符串")
except ZeroDivisionError:
    print("分母不能为0")

#try...expect相当于if else，在if内的代码执行中若碰到except后的错误就会执行except下的代码
#若写多个except需要遵循子类在上父类在下，因为py会按顺序匹配，若父类在上则会导致定位不准确


print(result )