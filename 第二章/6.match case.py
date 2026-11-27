#match...case 模式匹配 : 工作日程安排
# day = input("请输入星期几(1-7): ")
# day = input("请输入星期几（1-7）")
# match day:
#     case "1":
#         print("周一会议日")
#     case"2":
#         print("周二学习日")
#     case"3":
#         print("周三项目日")
#     case"4":
#         print("周四代码日")
#     case"5":
#         print("周五总结日")
#     case"6"|"7":
#         print("周末哈哈日")
#     case _: #匹配其他所有情况
#         print("输入错误")

# 案例: 基于match...case 实现一个简易的计算器，可以实现 + - * / 运算，用户输入需要运算的两个数以及运算符之后，就可以进行计算。
num1 = input("请输入第一个数")
oper = input("请输入运算符")
num2 = input("请输入第二个数")
match oper:
    case "*":
        s=float(num1)*float(num2)
        print(s)
    case"/" if float(num2) != 0:
        s=float(num1)/float(num2)
        print(s)
    case"+":
        s=float(num1)+float(num2)
        print(s)
    case"-":
        s=float(num1)-float(num2)
        print(s)
    case _:
        print("输入有误")

