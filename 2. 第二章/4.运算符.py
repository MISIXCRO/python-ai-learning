#运算符
# # # # # # # # # # # # #  算术运算符 : +  -  *  /  //  %  **  # # # # # # # # # # # # #
# print("10 + 4 = ", 10 + 4)  # 加
# print("10 - 4 = ", 10 - 4)  # 减
# print("10 * 4 = ", 10 * 4)  # 乘
# print("10 / 4 = ", 10 / 4)  # 除 - 2.5
# print("10 // 4 = ", 10 // 4) # 整除(结果为整数) - 2
# print("10 % 4 = ", 10 % 4)  # 取余/求模 - 2
# print("10 ** 4 = ", 10 ** 4) # 幂指数, 10的4次方 - 10000

# #案例：
# x = input("请输入x的值：")
# y = input("请输入y的值：")
# sum1 = float (x) + float (y)
# sum2 = float(x) - float(y)
# print(sum1)
# print(sum2)
#
# #练习1：求三个整数的平均值
# x = int(input("第1个数："))
# y = int(input("第2个数："))
# z = int(input("第3个数："))
# sum = (x + y + z) / 3
# print(sum)

# #练习2：输入梯形的上下底和高，求梯形面积
# s1 = float(input("上底为："))
# s2 = float(input("下底为："))
# h = float(input("高为："))
# s = (s1 + s2) * h / 2
# print(s)

# #练习3：圆的半径，计算圆的周长和面积
# r = float(input("半径为："))
# c = 2 * 3.14 * r
# s = r**2 * 3.14
# print(f"圆的周长为：{c}")
# print(f"圆的面积为：{s}")

#练习4 ：
# weight = float(input("您的体重(kg)为："))
# high = float (input("您的身高（m）为："))
# BIM = weight / high**2
# print(BIM)




#赋值运算符
# # # # # # # # # # # # #  赋值运算符: = += -= *= /= %= //= **=   # # # # # # # # # # # # #
# num = 85
#
# num += 10  # num = num + 10
# print("num += 10 后, num = ", num)  # 95
#
# num -= 10  # num = num - 10
# print("num -= 10 后, num = ", num) # 85
#
# num *= 10  # num = num * 10
# print("num *= 10 后, num = ", num) # 850
#
# # num /= 10  # num = num / 10
# print("num /= 10 后, num = ", num) # 85.0
#
# num //= 10 # num = num // 10
# print("num //= 10 后, num = ", num) # 8.0
#
# num %= 3  # num = num % 3
# print("num %= 3 后, num = ", num) # 2.0
#
# num **= 3  # num = num ** 3
# print("num **= 3 后, num = ", num) # 8.0


# # # # # # # # # # # # #  比较运算符: ==（等于）  !=（不等于）  >（大于）  >=（大于等于）  <（小于）  <=（小于等于）   # # # # # # # # # # # # #
# print("100 == 100 吗 : ", 100 == 100)    #True
# print("'100' == '100' 吗 : ", "100" == "100")    #True
# print("100 != 100 吗 : ", 100 != 100)   #False
#
# print("100 < 100 吗 : ", 100 < 100)    #False
# print("100 <= 100 吗 : ", 100 <= 100)  #True
#
# print("100 > 100 吗 : ", 100 > 100)   #False
# print("100 >= 100 吗 : ", 100 >= 100) #True

# #案例1.
# num = int(input( "请输入数字"))
# print(num % 2 == 0)
#
# #案例2.
# num = int(input("价格"))
# num2 = int(input("余额"))
# print(num2 >= num)

# #案例3.
# num = int(input("库存"))
# num2 = int(input("购买数量"))
# print(num >= num2)

# #案例4.
# price = int(input("餐价："))
# print(price <= 100)


# # # # # # # # # # # # #  逻辑运算符: and(同时成立)   or（成立其一）   not（取反T-->F）   # # # # # # # # # # # # #
# 案例1: 键盘输入一个整数, 判断这个数字是否在 10-20 之间 --> 在: True, 不在: False
# num = int(input("整数为："))
# print(f"{num}在10-20之间", num >= 10 and num <= 20)

# 案例2: 键盘输入一个整数, 判断这个数字是否不在10-20之间
num = int(input("整数为："))
print(f"{num}不在10-20之间", num <= 10 or num >= 20)