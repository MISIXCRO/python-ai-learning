# # if条件判断：如果分数超过680, 我就去清华读书
# score = int(input("您的分数为："))
# if score >= 680 :
#     print("卧槽大神！速来清华报道！")
# if score < 680 :
#     print("分数不够，菜就多练")

# #if案例: 结合前面学习的输入输出及if条件判断的知识，完成B站登录功能的实现（正确账号和密码为 18888888888/666888）
# #正确的账号密码
# current_account = "18888888888"
# current_password = "666888"
# #输入值
# your_account = input("账号：")
# your_password = input("密码：")
# #判断值
# if your_account == current_account and your_password == current_password:
#     print("登陆成功")
# if your_account != current_account and your_password != current_password:
#     print("账号或密码错误")
#
# #if案例: 结合前面学习的输入输出及if条件判断的知识，完成B站登录功能的实现（正确账号和密码为 18888888888/666888）
# #正确的账号密码
# current_account = "18888888888"
# current_password = "666888"
# #输入值
# your_account = input("账号：")
# your_password = input("密码：")
# #判断值
# if your_account == current_account and your_password == current_password:
#     print("登陆成功")
# else :
#     print("账号或密码错误")

# # if...elif...else 案例 : 根据用户输入的数字, 判断数字是正数 , 还是负数, 还是0
# num = int(input("请输入数字："))
# if num > 0 :
#     print("正数")
# elif num < 0 :
#     print("负数")
# else:
#     print("0")

# 案例: 三角形类型判断：根据输入的三个边的边长(正整数)，判定是等边三角形、等腰三角形、普通三角形 ，还是不能构成三角形。
#     1. 构成三角形的条件：两边之和大于第三边
#     2. 三角形判定规则：
#         三个边都相等: 等边三角形
#         两个边相等: 等腰三角形
#         三个边都不相等: 普通三角形
# a = int(input("三角形的第一个边"))
# b = int(input("三角形的第二个边"))
# c = int(input("三角形的第三个边"))
# if a + b > c and a + c > b and b + c > a: # 条件成立, 构成三角形
#     if a == b == c :
#         print(f"{a} {b} {c} 这三个边长构成等边三角形 ~")
#     elif a == b or b == c or c == a:
#         print(f"{a} {b} {c} 这三个边长构成等腰三角形")
#     else :
#         print(f"{a} {b} {c} 这三个边长构成等普通三角形")
# else:
#     print(f"{a} {b} {c} 这三个边长构成等不能构成三角形")


#练习1.判断奇偶
#要求：输入一个整数，输出它是奇数还是偶数。
# num = int(input("请输入一个整数"))
# if num % 2 == 0:
#     print(f"{num} 为偶数")
# else:
#     print(f"{num} 为奇数")

# 练习2：判断闰年
# 要求：输入一个年份，输出闰年还是平年。
# 规则（原话照抄）：
# 能被 4 整除、但不能被 100 整除 → 闰年 或者：能被 400 整除 → 闰年 其余都是平年
#
# year = int(input("请输入年份："))
# if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
#     print(f"{year}为闰年")
# else:
#     print(f"{year}为平年")

# 练习3：成绩等级（选做）
# 要求：输入 0–100 的分数，输出等级
# 90 及以上优秀｜80–89 良好｜60–79 及格｜60 以下不及格
# score = float(input("您的成绩为"))
# if score >= 60 :
#     if score >= 90:
#         print("你优秀极了！")
#     elif score >= 80 :
#         print("你是个良好公民！")
#     else:
#         print("你刚刚及格，很危险")
# else:
#     print("你拉完了，不及格！")

#判断质数
num = int(input("请输入一个正整数："))

if num < 2:                       # 空1：< 2 的数（也就是 1）直接判不是质数
    print(f"{num} 不是质数")
else:
    i = 2
    is_prime = True               # 空2：先假设它是质数

    while i < num:
        if num % i == 0:
            is_prime = False      # 空3：能整除 → 推翻了假设
            i = num               # 让它跳出循环
        i += 1

    if is_prime:                  # 空4：用标记变量下结论
        print(f"{num} 是质数")
    else:
        print(f"{num} 不是质数")