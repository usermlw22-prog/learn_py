#字典的特点

#key不能重复，value可以重复

dict={"a":1,"a":2}
print(dict)

dict1={"a":1,"b":1}
print(dict1)

dict1={(1):1}
print(dict1)

# 字典中的元素是无序的，因为是根据哈希值算的
# key必须是不可变对象，整数，元组，字符串
# 字典内存动态伸缩
# 字典内存占用较大