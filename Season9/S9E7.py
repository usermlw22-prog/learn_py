#字符串的比较

a="lzq"
b="zyc"
print(a>b)
#字符串的比较遵循化学中的官能团比大小原则，一个一个往后比
#而比较的的依据是unicode值
#可以通过内置ord函数看出字母对应值
print(ord("m"),ord("吗"))
#chr函数与之相反，可通过unicode值获取对应字符
print(chr(98))
