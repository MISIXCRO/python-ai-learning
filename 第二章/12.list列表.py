#列表操作
#定义
# s = [56,34,56,34,33,"A","Hello",True]
# print(type(s))

#访问列表元素
#获取
#print(s[0])#正向索引,从0开始
#[print(s[-1])]#反向索引,从-1开始

#修改
#s[5] = "ABC"
#print(s)

#删除
#del s[0]
#print(s)

#遍历
#for item in s:
#   print(item)


#列表切片
#语法:序列数据[开始索引(默认0):结束索引(默认到尾):步长(默认为1)]
#s = ["A","B","C","D","E","F"]
#print(s[0:5:1])

#list的能力和方法
# s = [45,34,22,14,64,45,234,54,23]

#1. append() 在列表的尾部追踪元素
# s.append(10086)
# print(s)

# 2. insert( , ) 在指定索引之前,插入该元素
# s.insert(0,92)
# print(s)

# 3. remove() 移除列表中第一个匹配到的值
# s.remove(75)
# print(s)

# 4. pop() 删除列表中指定索引位置的元素并返回(如果未指定, 默认删除最后一个)
# e = s.pop(1)
# print(e)

#5. sort(): 排序
# s.sort()
# print(s)

#6. reverse(): 反转列表元素
# s.reverse()
# print(s)



#练习
#1. 给猜数字加历史记录（改造现有代码）
# 你已经有能跑的猜数字了。改成：用列表存每次猜的数。

# 要求：
# 用 append 存进列表
# 最后打印整个列表
# 次数用 len(列表)，把 count 变量删掉
# 这是列表的第一个用处：它自己知道有多长，不需要另一个变量数。

# import random
# answer = random.randint(1, 100)
# high = 100
# low = 1
# s = []
# while True:
#     num = int(input("请输入你猜的整数:"))
#     if num == answer:
#         s.append(num)
#         print("恭喜您,游戏结束!")
#         break
#     elif num>answer:
#         high = num-1
#         s.append(num)
#         print(f"猜大了,答案在{low}-{high}之间")
#     else:
#         low = num + 1
#         s.append(num)
#         print(f"猜小了,答案在{low}-{high}之间")
# print(f"你猜了{len(s)}次,分别为{s},正确答案为{s[-1]}")

#2. 输入 5 个整数存进列表，输出最大值、最小值、平均值（保留 2 位小数）
# s  = []
# for item in range(1,6):
#     num = int(input("请输入整数"))
#     s.append(num)
# print(f"最大值为:{max(s)},最小值为{min(s)},平均值为{sum(s)/len(s):.2f}")
# print(s[1:4:1])

#3.去重（最难，做不出也算合格）
# 输入 8 个整数（允许重复）存进列表，输出去重后的列表，保持原来的顺序。
# 准备一个空列表装结果
# 遍历原来的列表，对每个数判断：它是不是已经在结果列表里了
# Python 里判断"在不在列表里"用 in：
# if x in 列表:      # 在
# if x not in 列表:  # 不在

# s = []
# for item in range(1,9):
#     num = int(input("请输入整数:"))
#     if num not in s:
#         s.append(num)
# print(s)