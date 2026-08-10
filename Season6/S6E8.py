#列表元素的修改

lst=[1,2,3,"mama","baba"]

#第一种：索引改，一次修改一个值
lst[0]=129
lst[3]="lzq"
print(lst)

#第二种：切片改
lst[0:3]=[0,0,0,0]
print(lst)
