#字符串的编码与解码

#unicode是码表，utf-8是解码方式

print("111".encode()) #输出的结果最前的b代表bytes，二进制

a="哈哈"
b=a.encode(encoding="UTF-8")
print(b)

c=b.decode(encoding="GBK")
print(c)
#编码解码必须使用同一种字符编码方式，否则会报错或输出不同内容

d=b.decode(encoding="UTf_8")
print(d)