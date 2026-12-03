# ----------------------------------------- 函数 - 变量的作用域 -----------------------------------------
# # 全局变量 : 在函数外部 或 函数的内部都是可以访问的 ;
# num = 100
#
# # 定义函数
# def circle_area(r):
#     # 布局变量: 只能在函数内部使用
#     pi = 3.14
#     area = pi * r * r

#      globals num

#     print("num = ", num) # 10000
#
#     return area
#
# # 调用函数
# c_area = circle_area(10)
# print(c_area)
#
# print("num = ", num) # 10000


# ----------------------------------------- 函数 - 传参方式 -----------------------------------------
# # 定义函数
# def reg_stu(name, age, gender, city):
#     print(f"注册成功, 姓名: {name}, 年龄: {age}, 性别: {gender}, 城市: {city}")
#     return {"name": name, "age": age, "gender": gender, "city": city}

# # 传参方式一: 位置参数----->优点:简洁;;缺点:可读性差,易出错,维护难
# stu = reg_stu("张三", 18, "男", "北京")
# print(stu)

# # 传参方式二: 关键字参数----->优点:可读性强,易维护和扩展;;缺点:代码繁琐
# stu = reg_stu(name="王林", age=28, gender="男", city="北京")
# print(stu)
#
# stu = reg_stu(age=20, gender="女", city="北京", name="李慕婉")
# print(stu)
#
# # 传参方式三: 位置参数 + 关键字参数 ---> 位置参数在前, 关键字参数在后
# stu = reg_stu("李慕婉", 20, gender="女", city="北京")
# print(stu)

# ----------------------------------------- 函数 - 默认参数 -----------------------------------------
#默认参数也称为缺省参数，用于在定义函数时，为参数提供默认值，调用函数时，可以不传递有默认值的参数。
# 定义函数
# def reg_stu(name, age, gender="男", city="北京"):
#     print(f"注册成功, 姓名: {name}, 年龄: {age}, 性别: {gender}, 城市: {city}")
#     return {"name": name, "age": age, "gender": gender, "city": city}
#
# # 调用函数
# stu = reg_stu("王林", 20)
# print(stu)
#
# stu = reg_stu("李慕婉", 18, "女")
# print(stu)
#
# stu = reg_stu("韩立", 22, city="上海")
# print(stu)

# ----------------------------------------- 函数 - 不定长参数(位置参数 *args --> 元组) -----------------------------------------
# 注意:传递的所有匹配的位置参数都会被args变量收集，这些参数会合并封装为一个元组，args是元组类型(注意并不会封装关键字参数)。
# 注意:args只是约定俗成的变量名，并不是关键字，这里可以使用任何合法的变量名(如*data)。

# 需求: 根据传入的这批数据, 计算这批数据的最小值, 最大值, 平均值
# def calc_data(*args):
#     min_data = min(args)
#     max_data = max(args)
#     avg_data = sum(args) / len(args)
#     return min_data, max_data, round(avg_data, 1)
#
# # 调用函数
# print(calc_data(2, 7, 9, 10, 45))
#
# print(calc_data(2, 7, 9, 10, 45, 73, 37, 93, 92, 111, 222))

# ----------------------------------------- 函数 - 不定长参数(关键字参数 **kwargs --> 字典) ----------------------------------
# 注意:参数是以"键=值"形式传递的关键字参数，这些"键=值"参数都会被kwargs接受，并合并封装为一个字典类型，
# 注意:kwargs只是约定俗成的变量名，并不是关键字，这里可以使用任何合法的变量名(如**options)
# 需求: 根据传入的这批数据, 计算这批数据的最小值, 最大值, 平均值
def calc_data(*args, **kwargs):
    """
    根据传入的这批数据, 计算这批数据的最小值, 最大值, 平均值
    :param args: 不定长位置参数, 需要计算的这批数据
    :param kwargs: 不定长关键字参数
         round: 保留的小数位个数
         print: 是否打印输出
    :return: 最小值, 最大值, 平均值
    """
    min_data = min(args)
    max_data = max(args)
    avg_data = sum(args) / len(args)

    if kwargs.get("round") is not None:
        avg_data = round(avg_data, kwargs.get("round"))

    if kwargs.get("print"):
        print(f"计算出来的最小值: {min_data}, 最大值: {max_data}, 平均值:{avg_data}")

    return min_data, max_data, avg_data

# 调用函数
# print(calc_data(2, 7, 9, 10, 45, round=3, print=True))

print(calc_data(2, 7, 9, 10, 45, 73, 37, 93, 92, 111, 222, round=4, print=False))


# 1.什么是不定长参数?
# 参数个数不确定，此时就可以使用不定长参数解决这类问题
# 2.不定长参数的分类?
# *args:不定长位置参数，函数调用时，通过位置参数传递多个参数封装到一个元组(tuple)中
# **kwargs:不定长关键字参数，函数调用时，通过关键字参数传递多个参数封装到一个字典(dict)
# 3.*args与**kwargs的应用场景?





