#try expect else finally终极结构

try :
    a=int(input("请输入第一个数字"))
    b=int(input("请输入第二个数字"))
    result=a/b

except ValueError :
   print("integer only")

except BaseException as daobo :
    print("The fault is ",daobo)

else :
    print(result)

finally:
    print("Thanks")

#逻辑为try中若无错误则执行else，有错误执行except
'''
           try
          /   \
     except   else
         \     /
         finally
'''
#except和else并列，不管执行哪一个最后都会执行finallu