import sys

#字符串的驻留机制
a="mama"
b="mama"
c="mama"
print(id(a))
print(id(b))
print(id(c))
print(a is b is c)

'''
是一种仅保留一份相同且不可变的字符串的方法
相同的字符串会被归为统一地址，每次赋值的时候不会新开辟一块空间，而是把已有的地址赋值给新的变量
'''

'''
能驻留的字符串类型
1，符合标识符的字符串(字母，数字，下划线)
   例如
   a="abc#"
   b="abc#"
   这其中因为#不是标识符字符串，所以无法驻留（但是在vscode这种ide中做了自动优化，默认他们在统一地址

2，字符串只在编译的时候进行驻留，运行时驻留，类似以下的非注释代码

3.【-5，256】之间的数字可以驻留，因为已经提前建好缓存，而其他数字没有
'''

a="a"+"b"         #编译中完成
b="a".join("b")   #运行时完成
print(a is b)

a=-5
b=-5
print(a is b)
a=-6
b=-6
print(a is b)
#这里两个都是true的原因是vscode先编译一次，强制放同一个内存地址

c="aa"+"bb"
d="aa"+"bb"
c=sys.intern(d)
print(c is d)
#sys模块中的intern函数可以强制把两个无法直接驻留的字符串干到同一个内存地址

a="aaa"
b="bbb"
a=sys.intern(b)
print(a is b)
print(id(a),id(b))
print(a,b)

#进行字符串拼接的时候优先选择.join方法而非+，因为后者更浪费性能
a="aaa"
b="bbb"
print("".join((a,b)))
#.join方法是"连接符".join(iterable)

print(".".join({"aaa","bbb","ccc"}))