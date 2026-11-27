#for循环
#while 循环是通过条件表达式来控制是否要进行下一次循环。
#for循环，本质是一种轮询机制，对一批内容进行逐个处理
# msg = input("请输入需要遍历的字符串")
# for s in msg:#s为遍历出的元素；msg为输入要遍历的字符串
#     print(f"元素：{s}")
# else:
#     print("循环结束")

# range语句
# 作用:生成指定规则的数字序列
# 用法1:range(end)->获取一个从@开始，到end结束的数字序列(不含end本身)
# range(5)获取的数据就是 0,1,2,3,4

# 用法2:range(start,end)->获取一个从start开始，到end结束的数字序列(不含end本身)
# range(2,8)获取的数据就是 2,3,4,5,6,7

# 用法3:range(start,end,step)->获取一个从start开始，到end结束的数字序列，step步长(不含end本身)
# range(0,10,2)获取的数据就是0,2,4,6,8


# 案例1: 计算 1-100 之间所有的奇数之和
total = 0
for i in range(1,101):
    if i % 2 == 1:
        total += i

print(f"1-100之间的奇数累加之和: {total}")


# 案例2: 计算 100-500 之间所有3的倍数的数字之和
total = 0
for i in range(100,501):
    if i % 3 == 0:
        total += i
print("100-500 之间所有3的倍数的数字之和:  ", total)

total = 0
for i in range(102,501,3):
    total += i
print("100-500 之间所有3的倍数的数字之和:  ", total)
