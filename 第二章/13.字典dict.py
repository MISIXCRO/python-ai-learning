# 字典 -- key不能重复(如果重复, 后面的值, 会覆盖前面的值)、key必须得是不可变类型（str，int，float，tuple）
# 定义字典
# dict = {"key":value}
# dict1 = {"王林":670, "李慕婉":608, "徐立国":580, "韩立":688}
# print(dict1)
# print(type(dict1))
#
# # key必须得是不可变类型（str，int，float，tuple）, 不能是 list、set、dict
# dict2 = {0:670, 1.5:608, (1,2):580, ('A','B'):688}
# print(dict2)

# # 访问
# print(dict1["李慕婉"]) # 获取
# dict1["李慕婉"] = 688 # 修改
# print(dict1)

# ---------------------------------------- 字典 常见操作 ---------------------------------------
# # 添加 - key不存在就是添加
# dict1["涛哥"] = 550
# print(dict1)
#
# # 修改 - key存在就是修改
# dict1["涛哥"] = 620
# print(dict1)
#
# # 查询
# print(dict1["涛哥"]) # 根据key获取value
# print(dict1.get("涛哥")) # 根据key获取value
#
# print(dict1.keys()) # 获取所有的key
# print(dict1.values()) # 获取所有的value
# print(dict1.items()) # 获取所有的键值对 key:value------------for s,m in x.items
#
# # 删除
# score = dict1.pop("许立国") #score = value = 580
# print(score)
# print(dict1)
#
# del dict1["韩立"]
# print(dict1)
#
#
# # 遍历
# for k in dict1.keys():
#     print(f"{k} : {dict1[k]}")
#
# for item in dict1.items():
#     print(f"{item[0]} : {item[1]}")
#
# for k,v in dict1.items():
#     print(f"{k} : {v}")

# 案例:
#     开发一个购物车管理系统，实现商品信息的添加、修改、删除、查询和统计功能。系统使用嵌套字典结构存储商品数据，通过控制台菜单与用户交互。
#     具体功能如下：
#         1. 添加购物车：用户根据提示录入商品名称、以及该商品的价格、数量，保存该商品信息到购物车。
#         2. 修改购物车：要求用户输入要修改的购物车商品名称，然后再提示输入该商品的价格、数量，输入完成后修改该商品信息。
#         3. 删除购物车：要求用户输入要删除的购物车名称，根据名称删除购物车中的商品。
#         4. 查询购物车：将购物车中的商品信息展示出来，格式为："商品名称: xxx, 商品价格: xxx, 商品数量: xxx"。
#         5. 退出购物车
#
#  结构: shopping_cart = {"Meta80": {"price": 6999, "num": 2}, "鼠标": {...}}

#1.制作菜单

menu = """
 ########### 购物车系统 ##########
 #         1. 添加购物车         #
 #         2. 修改购物车         #
 #         3. 删除购物车         #
 #         4. 查询购物车         #
 #         5. 退出购物车         #
 ###############################
"""
# print("欢迎使用购物车系统")
# shopping_cart = {}
#
# #2.执行的具体操作
# while True:
#     print(menu)
#     choice = input("请选择要执行的操作")
#     match choice:
#         case "1":  # 添加购物车
#             goods_name = input("请输入商品名称")
#             goods_price = float(input("请输入商品价格"))
#             goods_num = int(input("请输入商品数量"))
#
#             # 如果商品存在，则不执行添加
#             if goods_name in shopping_cart:
#                 print("该商品已存在，请重新选择")
#             else:
#                 shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
#                 print("添加商品完毕")
#
#         case "2":  # 修改购物车
#             goods_name = input("请输入要修改的商品名称")
#             # 如果商品不存在，则重新选择
#             if goods_name not in shopping_cart:
#                 print("该商品不存在，请重新选择")
#                 continue
#             else:
#                 goods_price = input("请输入商品最新的价格")
#                 goods_num = float(input("请输入商品最新的数量"))
#                 shopping_cart[goods_name] = {"price": goods_price, "num": goods_num}
#                 print("修改商品完毕")
#         case "3":  # 删除购物车
#             goods_name = input("请输入要删除的商品名称")
#
#             # 如果商品不存在，则提示错误信息
#             if goods_name not in shopping_cart:
#                 print("商品不存在，请重新选择")
#             else:
#                 del shopping_cart[goods_name]
#                 print("商品删除完毕")
#
#         case "4":  # 查询购物车
#             if not shopping_cart:
#                 print("购物车是空的")
#                 continue
#
#             for goods_name in shopping_cart.keys():
#                 goods_info = shopping_cart[goods_name]
#                 print(f"商品名称：{goods_name}，商品价格{goods_info['price']}, 商品数量:{goods_info['num']}")
#
#         case "5":  # 退出购物车
#             print("滚吧您")
#             break
#         case _:
#             print("非法操作，不支持！")


# scores = {
#     "张三": {"语文": 90, "数学": 85, "英语": 78},
#     "李四": {"语文": 88, "数学": 92, "英语": 76},
#     "王五": {"语文": 75, "数学": 98, "英语": 82}
# }
# max_total = 0
# max_name =""
#
# average = 1
# for name in scores.keys():
#     score_name =scores[name]
#     print(f"姓名:{name}",end = " ")
#     s = []
#     sum = 0
#     for subject, score in score_name.items():
#         print(f"科目:{subject},分数{score}",end = "  ")
#         s.append(score)
#     for i in range (len(s)):
#         sum+= s[i]
#     average = sum / len(s)
#
#     print(f"总分为{sum},平均分为{average}",end =" ")
#     if sum > max_total :
#         max_total = sum
#         max_name = name
#     print()
# print(f"总分最高：{max_name}，{max_total} 分")


scores = {
    "张三": {"语文": 90, "数学": 85, "英语": 78},
     "李四": {"语文": 88, "数学": 92, "英语": 76},
     "王五": {"语文": 75, "数学": 98, "英语": 82}
  }
max_score = 0
max_name = " "
for name in scores.keys():
    print(f"姓名:{name}",end =" " )
    sum = 0
    average = 1
    for subject , score in scores[name].items():
        sum = sum + score
        average = sum / len(scores[name])
        print(f"科目:{subject},成绩:{score}",end =" ")
    if sum > max_score:
        max_score = sum
        max_name = name
    average = sum / len(scores[name])
    print(f"总分为{sum},平均分为{average:.2f}")

    print()
print(f"得分最高者为{max_name},分数为{max_score}")