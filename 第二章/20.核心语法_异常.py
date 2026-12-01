#什么是异常:
#异常(也称为Bug)就是程序运行过程中出现的错误，它会中断程序的正常执行流程。

# 程序运行过程中出现异常，有两种处理方案:
# 1.不做处理:整个程序因为一个Bug，中断执行。(之前编程的程序)
# 2.捕获异常:按照我们自己的处理方式，处理完异常，程序继续执行。

# 异常处理
# try:
#     print("=============================")
#     print(my_name)
#     print("=============================")
# except NameError as e: # 捕获的是 NameError 类型的异常
#     print("程序运行出错了, 请联系管理员 ~ : 异常信息: ", e)
#finally:
#   print("释放资源 ~ ")



# try:
#     print("=============================")
#     # print(my_name)
#     # print(1 / 0)
#     # print("ABC"[10])
#     print("ABC".hello)
#     print("=============================")
# except NameError as e: # 捕获的是 NameError 类型的异常
#     print("名字不存在, 请检查变量或函数名字, 异常信息: ", e)
# except ZeroDivisionError as e:
#     print("0不能做除数, 异常信息: ", e)
# except IndexError as e:
#     print("索引错误, 异常信息: ", e)

# except Exception as e: # 捕获所有的异常
#     print("程序运行出错了, 请联系管理员, 错误信息: ", e)
# finally: # 无论程序是否正常运行, finally代码块中的代码都会运行
#     print("资源释放 ~")

#小结:
# 1.为什么要捕获异常?
# 当程序运行出现异常，提供预案，处理异常，而不是让其中止程序运行


# 异常的传递
def fun1():
    print("fun1 ... running ...")
    fun2()

def fun2():
    print("fun2 ... running ...")
    fun3()

def fun3():
    print("fun3 ... running ...")
    print(my_color)

if __name__ == '__main__':
    try:
        fun1()
    except Exception as e:
        print("程序运行出错了, 请联系管理员, 错误信息: ", e)




