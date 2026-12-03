#导入模块 -------->调用模块: 模块名,功能名
# 第一种:
import random
for i in range(100):
    print(random.randint(1, 100))
# 第二种
import random as rd
for i in range(100):
    print(rd.randint(1, 100))

#2.导入模块中的功能 from ... import ... ---->调用方式:功能名 / 别名
#第一种:
from random import randint
for i in range(100):
    print(randint(1, 100))
# 第二种:
from random import randint as rd
for i in range(100):
    print(rd(1, 100))


#1. 什么是模块?有什么作用
#模块:就是一个python文件(.py)，其中就包含了变量、函数、类，以及可执行的代码。
#作用:提高代码复用性，降低开发门槛

#2.导入模块的常用语法?
# import模块名[as 别名]
# from 模块名 import 功能名[as别名]
# from 模块名 import*