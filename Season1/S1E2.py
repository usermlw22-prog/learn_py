#输出形式与转义字符

#不换行输出，即输出内容在同一行
print("hello","world","mama")
print("hello"+"world"+"mama")

#换行输出
print("hello\nworld")

#转义字符
#换行转义/n,制表符转义/t,反斜杠转义\\,单引号转义\',双引号转义\"

#/n n为newline，即换行
print("hello\nworld")
#/t t为tab，即制表符，会用空格填充一个tab的宽度
print("hello\tworld")#一个tab指四个空格，在helloworld中hello的hell占了一个tab位，o在第二个tab位占了一个格，所以此时tab填充第二个tab位的后三个格
print("hello\t\tworld")#hell占一个tab位，此时第一个\t占了o所在tab位的后三个格，第二个\t占据了一整个tab位
print("helloooo\tworld")#hell占了一个tab位，oooo占了一个tab位，所以此时的\t单独占据一个tab位
#\r r为return 即回车 会覆盖掉\r前面的输出内容
print("mama\rbaba")#因为把\r前面的内容退没，即退没mama，即只输出baba
#\b b为backspace，即退一个格
print("mama\bbaba")#\b退一个格即把a退没，输出mambaba

#special usage
print("\\")#The first \ is an escape character,so it won't be printed,the second \ is just a normal character,so when u write double \,it will be printed only once
#so when u want to print double \,u need to write double double \,that means \\\\
print("\\\\")
#escape the "
#when u wanna print mama says :"hahahha" it gonna be return syntax error
#kinda this print("mama says :"hahahha""),cause of the double "",its gonna return error
#in order to figure out this problem, u can use the \
print("mama says :\"hahahha\"")
#or u can just change the ' and "
print('mama says :"hahahha"')

#原字符
#原字符，即使字符串中的转义字符不起作用，只需要在字符串前面加r或R
print(r"mama\nbaba")
#小细节，最后一个字符不能是反斜杠
#字符后加反斜杠即把后面的‘吃掉，使字符串无法闭合
#print(r"mama\")这样就是不合法的
print("mamababa\\")#这样就合法了，因为\\中前一个\把后一个转义成了普通字符