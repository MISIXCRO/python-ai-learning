# 1. 导入模块
# import utils.my_fun
#
# utils.my_fun.log_separator1()
# utils.my_fun.log_separator2()

# from utils import my_fun
#
# my_fun.log_separator1()
# my_fun.log_separator2()
# my_fun.log_separator3()

# 注意: 如果要通过 from utils import * 导入包下的所有模块, 需要 __init__.py 文件中添加 __all__=[]
# from utils import *
#
# my_fun.log_separator1()
# my_fun.log_separator4()
#
# print(my_var.PI)
# print(my_var.NAME)

# 2. 导入模块中的功能
# 相对路径: 从当前文件所在目录开始查找
from utils.my_fun import log_separator1, log_separator3

# 绝对路径: 从项目的根目录下开始查找
from 第二章.utils.my_fun import log_separator1, log_separator3

log_separator1()
log_separator3()


# 1.什么是包?有什么作用?

# 包就是一个文件夹，里面可以存储很多Python模块(py文件)，通过包可以对模块进行归类
#
# 2.__init__.py文件的作用?

# 标识这是一个包，而不是普通的文件夹
# 控制在import*时导入的模块列表(__all__变量)

# 3.导入包的方式?

#import 包名.模块名
# from 包名 import模块名
# from
# 包名 import*
# from 包名.模块名import 功能名
# from 包名.模块名import*


