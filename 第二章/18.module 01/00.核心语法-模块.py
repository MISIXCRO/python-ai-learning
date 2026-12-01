#模块:
#Python模块(module):一个.py文件就是一个模块，模决是Python程序的基本组织单位。
# 在模块中可以定义变量、函数、类，以及可执行的代码。
#内置模块:
# math(数学计算)
# os(操作系统)
# datetime(日期时间)
# re(正则)
# random(随机数)
# sys(系统参数)
# time(时间访问)
# csv(csv文件操作)
# 自定义模块

#模块导入方式:
#在使用模块中提供的功能前,必须得先导入,再使用
# 导入模块如下:
#1.import 模块名; eg:import random, os ; 模块名,功能名 ; 调用方式: random.randint(10,100)
#2.import 模块名; as 别名; eg:import random as rd ; 别名,功能名 ; 调用方式: rd.randint(10,100)
#3.from 模块名 import 功能名; from random import randint,choice(要从random导入randint和choice); 功能名 ; 调用方式:randint(10,100)
#4.from 模块名 import 功能名 as 别名; from random import randint as rint; 别名 ; 调用方式:rint(10,100)
#5.from 模块名 inport * ; from random import * ; 功能名 ; 调用方式:randint(10,100)



# 包
#包:本质就是一个文件夹，该文件夹中可以包含若干python模块(.py文件)，文件夹下还包含了一个__init__.py。
#作用:模块文件较多时，用来管理多个模块。(包的本质也是一个模块)
