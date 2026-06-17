#二进制
#电脑只认二进制
#bit(位)位出现，一个bit只能是0或1
#八个bit组成一个byte(字节)
#1024byte组成1KB
#1024KB组成一个MB
#1024个MB组成一个G
#1024个G组成一个T

#一个byte最多表示2**8即256种字符
#ASCII码表 Unicode(中英均用2个byte表示) UTF-8(英用ASCII表示，中文用3个byte表示)
#码表中每个字母和文字都对应一个数字(十六进制，十进制，二进制表示均可），例如“乘”在unicode对应16进制的4e58

#可以通过chr函数用对应文字或符号的Unicode码表表示出对应文字或符号
print(chr(20056))#chr()后面默认加十进制的unicode编码
print(chr(0x4e58))#0x代表告诉电脑后面输入的是十六进制
print(chr(0b100111001011000))#0b代表告诉电脑后面输入的是二进制

#ord()函数和chr函数相反
print(ord("宫"))
print(ord("在"))
print(ord("泽"))
print(ord("g"),ord("z"),ord("z"))