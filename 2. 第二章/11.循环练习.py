# 第一题：不断输入整数（每行一个），输入 -1 时结束（-1 不算数据）。
# 结束后输出：
# 一共输入了几个数
# 总和
# 平均值（保留 2 位小数）
#我用while，因为输入的数量不知道
# total = 0
# i = 0
# while True:
#     num = int(input("请输入整数："))
#     if num != -1:
#         total+=num
#         i+= 1
#         average = round(total/i,2)#round 保留两位小数
#     else:
#         break
# if i == 0:
#     print(f"本次一共输入{i}个数，总和为{total}，平均值为空")
# else:
#     print(f"本次一共输入{i}个数，总和为{total}，平均值为{average:.2f}")# x:.2f 保留两位小数

#我用for，因为n是一个输入的确定整数值，所以区间确定
#第二题：阶乘
# 输入一个非负整数 n，输出 n!（n 的阶乘 = 1 × 2 × … × n）。
# n = int(input("输入一个非负整数:"))
# total = 1
# for i in range (1,n+1):
#     total = total * i
# print(total)

#我用for套for，因为横竖都知道，且需要两个循环
#第三题： 直角三角形
# 输入行数 n，打印 n 行的 * 直角三角形：
# n = int(input("输入三角形的边长："))
# for i in range (1,n+1):
#     for j in range (1,i+1):
#         print("*", end = "")
#     print()

#我用for，因为1-100范围确定
#第四题：1 到 100 的所有质数
# 输出 1~100 之间所有的质数，每行一个。最后输出一句：一共 X 个。
# count = 0
# for i in range (2,101):
#     is_prime = True
#     for j in range (2,i):
#         if i % j == 0:
#             is_prime = False
#             break
#     if is_prime:
#         print(i)
#         count += 1
# print(count)


# 系统里预设正确密码是 "123456"（字符串，不是数字）
# 用户最多可以输入 3 次
# 输对 → 打印 登录成功，第 N 次输入正确
# 3 次全错 → 打印 账号已锁定
# num = 0
# real_password = "123456"
# for i in range (1,4):
#     password = input("请输入密码：")
#     if password != real_password:
#         num+=1
#         print("密码错误")
#     else:
#         print(f"登录成功，第{num}次输入正确")
#         break
# else :
#     print("账号已锁定")




# 案例2: 猜数字游戏
# 1. 系统随机生成一个随机数
# 2. 用户根据提示猜数字，并将所猜的数字输入系统
# 3. 如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
# 4. 如果猜对，系统自动退出，游戏结束

# import random
# answer = random.randint(1, 100)
# count = 0
# high = 100
# low = 1
# while True:
#     num = int(input("请输入你猜的数字:"))
#     if num == answer:
#         count += 1
#         print("恭喜您!")
#         break
#     elif num > answer :
#         count +=1
#         high = num-1
#         print(f"猜大了,答案在{low}-{high}之间")
#     else:
#         count +=1
#         low = num+1
#         print(f"猜小了,答案在{low}-{high}之间")
#
# print(f"游戏结束,您猜了{count}次")




# 案例2: 猜数字游戏
# 1. 系统随机生成一个随机数
# 2. 用户根据提示猜数字，并将所猜的数字输入系统
# 3. 如果猜错，系统给出提示是猜大了，还是猜小了，然后继续输入猜的数字
# 4. 如果猜对，系统自动退出，游戏结束



# import random
# answer = random.randint(1, 100)
# count = 0
# high = 100
# low = 1
# while True:
#     num = int(input("请输入你猜的整数:"))
#     count+=1
#     if num == answer:
#         print("恭喜您,游戏结束!")
#         break
#     elif num>answer:
#         high = num-1
#         print(f"猜大了,答案在{low}-{high}之间")
#     else:
#         low = num + 1
#         print(f"猜小了,答案在{low}-{high}之间")
# print(f"你猜了{count}次")

# all_positive = True          # 空1：先假设什么？
#
# for i in range(1, 6):
#     num = int(input(f"请输入第{i}个数："))
#     if num <= 0:               # 0 和负数都不算正数
#         all_positive = False  # 空2
#
# if all_positive:                     # 空3：看哪个变量？
#     print("5 个数全是正数")
# else:
#     print("有非正数")

# 在 101 到 200 之间，找出第一个能被 17 整除的数，打印出来。
# 结果应该是 102。
# 要求：找到就立刻停，不要检查完 200 个数。
# 进阶：如果整个区间里没有这样的数，打印「没找到」。
count = 0
for i in range (101,201):
    if i % 17 == 0:
        print(i)
        count+=1
        break
if count == 0:
    print("没找到")