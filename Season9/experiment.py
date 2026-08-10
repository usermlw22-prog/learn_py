#判断字符串的方法

#判断字符串是不是合法标识符
print("mama".isidentifier())
print("11_1".isidentifier())
print("##a".isidentifier())

print()

#判断字符串是否全部由空白字符组成
print("".isspace()) #啥都没有不算空白字符，只能算空
print("  ".isspace())
print("\t".isspace())
print("\n".isspace())

print()

#判断字符串是否全部由字母组成
print("mama".isalpha())
print("111".isalpha())
print("hhh1".isalpha())
print("压力".isalpha())#中文也算全部由字母组成

print()

#判断字符串是否完全由十进制数字组成
print("111".isdecimal())
print("3.14".isdecimal())
print("四".isdecimal())
print("4四".isdecimal())
#由上可见之由纯十进制数字才可以，中文，小数点，罗马数字存在都不行

print()

#判断字符串是否完全由数字组成
print("111".isnumeric())
print("1.1".isnumeric())
print("四".isnumeric())
#可以看出罗马数字和中文的数字都可以被识别但是小数点存在仍然识别不了

print()

#判断字符串是否完全由字母或数字组成
print("1".isalnum())
print("1哈哈".isalnum())
print("1.gha".isalnum())

