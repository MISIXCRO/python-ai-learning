#案例1:  根据输入的用户名密码执行登录操作，具体要求如下：
# 1. 正确的用户名和密码为admin/666888 、zhangsan/123456、taoge/888666
# 2. 输入用户名和密码进行登录，直到登录成功，程序结束运行; 如果登录失败，则继续输入用户名和密码进行登录
# 3. 输入的用户名和密码不能为空！
# 4. 登录成功：输出 "登录成功，进入B站首页~"
# 5. 登录失败：输出 "用户名或密码错误, 请重新输入!"
# while循环是不知道循环多少次
# for 循环是知道循环多少次

# break: 只能够出现在循环中, 表示结束、跳出循环的含义(break跳出循环时, while后面的else中的代码将不会执行)
# continue: 只能够出现在循环中, 表示中断本次循环, 直接进入下一次循环

# i = 0
# while True :
#     user_name = input("请输入正确的用户名：")
#     password = input("请输入正确的密码：")
#     if user_name == "" or password == "":
#         print("用户名和密码不能为空，请重新输入")
#         continue
#     if user_name == "admin" and password == "666888" :
#         print("登陆成功！")
#         break
#     elif user_name == "zhangsan" and password == "123456" :
#         print("登陆成功！")
#         break
#     elif user_name == "taoge" and password == "888666" :
#         print("登陆成功！")
#         break
#     else :
#         print("用户名或密码错误，请重新输入")


# 案例2: 猜数字游戏
# 1. 系统随机生成一个随机数
# 2. 用户根据提示猜数字，并将所猜的数字输入系统
# 3. 如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
# 4. 如果猜对，系统自动退出，游戏结束

import random
answer = random.randint(1, 100)
count = 0
while True:
    num = int(input("请输入你猜的数值"))
    count += 1

    if num == answer:
        print(f"恭喜您，答案正确，即为{num},且次数为{count}")
        break
    elif num > answer:
        print("猜大了")

    else:
        print("猜小了")


