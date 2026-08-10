#函数的返回值

def indentify(a:list) :
    odd=[]  #存奇数
    even=[] #存偶数
    for i in a :
        if i%2==1 :
            odd.append(i)
        else :
            even.append(i)
    return odd,even

lst=[1,2,3,4,5,6]
dict={}
print(indentify(lst))

'''
函数的返回值
（1）可以不给调用处任何返回，只调用，例如（1）
（2）函数的返回值，如果是一个，则直接返回类型
（3）函数的返回值，如果是多个，则返回的类型为元组
'''

#（1）
def a():
    print(111)

a()

#（2）
def b():
    return 222

print(b(),type(b()))

#（3）
def c():
    return 333,444

print(c(),type(c()))