#字符串的替换和合并

#字符串的替换
a="hello,python"
b=a.replace("thon","jj")
c=a.replace("aaa","ad")  #对于这种替换的元素不存在的时候会直接返回原字符
print(b)
print(a==c,a is c)

#字符串的合并
a="*".join(("haha","1","2"))
print(a)
#"分隔符".join(iterable)
