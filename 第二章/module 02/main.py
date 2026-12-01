# 导入自定义模块
# import my_fun

# 使用模块中的功能
# print(my_fun.PI)
# print(my_fun.NAME)
#
# my_fun.log_separator1()
# my_fun.log_separator3()


# 导入自定义模块中的功能
# from my_fun import log_separator1,log_separator3,PI,NAME
from my_fun import * #导入my_fun里的所有功能

# 使用模块中的功能
print(PI)

log_separator1()
log_separator3()

#__all__
#-_all__是一个模块级别的特殊变量，用于指定 from 模块名import*时会导入哪些功能(*通配了哪些功能)。
#注意:all控制的是from...import*时，要导入的功能，并不会影响直接导入具体的功能(如:from...import功能)