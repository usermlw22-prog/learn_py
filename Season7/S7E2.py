#获取字典元素

dict={"mama":1,"baba":2,"yali":3,"haha":4}

#一下索引的都是键

#法一 中括号
print(dict["mama"])

#法二 get方法
print(dict.get("baba"))

#两种方法的区别在于若索引的键不存在则法一会报错，法二则会返回None
print(dict["jja"])
print(dict.get("jja"))
#同时get方法也可设置一个value，在索引不存在的时候返回value值
print(dict.get("haha",111))
print(dict.get("jja",111))