#字典的增删改以及判断操作

age={"lzq":99,"zyc":18,"gzz":20}

#key的判断
print("yyc" in age)
print("yyc" not in age)

#删除元素
del age["lzq"]
print(age)
age.clear()
print(age)

age={"lzq":99,"zyc":18,"gzz":20}

#新增元素
age["yyc"]=78
print(age)

#修改元素
age["gzz"]=21
print(age)