# 循环嵌套: 根据输入的长方形的长度 m, 宽度 n , 打印一个长方形 ;
#
#     如下: 是一个长度为10 , 宽度为5 的长方形
#      *  *  *  *  *  *  *  *  *  *
#      *  *  *  *  *  *  *  *  *  *
#      *  *  *  *  *  *  *  *  *  *
#      *  *  *  *  *  *  *  *  *  *
#      *  *  *  *  *  *  *  *  *  *
#
#      print("*") : 自带换行效果 , 每一次执行都会输出新的一行中 ;
#      print("*", end=""): end表示的是每一次输出以什么结束; 默认 \n, 表示换行 .


# m = int(input("长为："))
# n = int(input("宽为："))
# for j in range (n):
#     for i in range(m):
#         print("*", end = "  ")
#     print()


#打印99乘法表

for j in range(1,10): #外层循环控制行
    for i in range(1,j+1): #内层循环控制列
        print(f"{i} x {j} = {i*j} ",end = "\t")
    print()















