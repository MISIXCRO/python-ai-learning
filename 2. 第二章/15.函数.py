#函数
#函数是组织好的,可重复使用的,用来实现特定功能的代码片段
#定义:
#def 函数名(参数列表):
#   函数体
#   ......
#   return 返回值
# 调用函数
#函数名(参数)
# 注意: 函数定义的时候并不会执行, 只有在调用函数的时候, 函数体的逻辑才会执行 ; 函数必须先定义, 后调用;
#eg:
#def out_line():
#   print("-----------")
#调用函数
# out_line()

#函数的参数与返回值
#计算圆的面积:
def circle_area(r):
    """
    该函数是根据圆的半径,计算圆的面积
    :param r : 半径
    :return : 圆的面积
    """
    area = 3.14 * r * r
    return area
s = circle_area(10)
print(s)

#计算长方形的面积
def rectangle_area(l,w):
    """
    该函数是根据长方形的长度和宽度,计算长方形的面积
    :param l : 长度
    :param w : 宽度
    :return : 长方形的面积
    """
    area = l * w
    return area
s = rectangle_area(5,3)
print(s)

#圆的面积和周长----->多个返回值会封装到元组之中
def circle_area_length(r):
    return  3.14 * r * r , round(2 * 3.14 * r,1) #------->round(x,y),,y为保留的位数
al = circle_area_length(10)
print(al)

area,length= circle_area_length(10)#------->解包
print(area)
print(length)

#函数的说明文档(Docstring)是写在函数开头，用三个引号包裹的字符串，用于解释函数的功能、参数、返回值等信息，方便调用者清楚函数的具体作用及细节。
def circle_area_len(r):
    """"
    该函数用于圆的半径,计算圆的面积和圆的周长
    :param r 圆的半径
    :return: 圆的面积,圆的周长
    """
    return 3.14 * r * r , round(2 * 3.14 * r,1)
al = circle_area_len(10)
print(al)


#函数的嵌套调用
# 嵌套调用指的是一个函数中,又调用了另外一个函数
#函数调用遵循栈结构,最后被调用的函数最先返回LIFO(last in first out,后进先出)
def function_a():
    print("hello")
    function_b()
    print("hello2")
def function_b():
    print("hello3")
    function_c()
    print("hello4")
def function_c():
    print("hello5")
function_a()

print("-------------------------------------")

def function_a():
    print("a ... before")
    function_b()
    print("a ... after")

def function_b():
    print("b ... before")
    function_c()
    print("b ... after")

def function_c():
    print("c ...")

function_a()

print("函数调用完毕 ~")


#案例:
# 案例1: 定义一个函数：
# 根据传入的底和高计算三角形面积的函数（三角形面积 = 底 * 高 / 2）。
def triangle_area(l,h):
    """
    该函数用于三角形底和高,计算圆的面积
    :param l 三角形的底
    :param h 三角形的高
    :return: 三角形的面积
    """
    area = l * h / 2
    return area
s = triangle_area(5,3)
print(s)

# 案例2: 定义一个函数：计算传入的字符串中元音字母的个数（元音字母为 aeiouAEIOU）。
def count_aeiou(s):
    """
    统计字符串中元音字母的个数
    :param s: 字符串
    :return: 元音字母的个数
    """
    num = 0
    for i in s:
        if i in "aeiouAEIOU":
            num+=1
    return num
print(count_aeiou("Hello Python Hello World OK"))


# 案例3: 定义一个函数：计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分(保留1位小数)，并返回。
def score(score_list):
    """
    计算传入的班级学员高考成绩列表中成绩的最高分、最低分、平均分
    :param score_list: 分数列表
    :return: 最高分, 最低分, 平均分
    """
    max_score = max(score_list)
    min_score = min(score_list)
    avg = round(sum(score_list) / len(score_list),1)
    return max_score, min_score, avg
score_list = [508,555,352,125,487,569]
max_score, min_score, avg = score(score_list)
print("max_score:", max_score)
print("min_score:", min_score)
print("avg:", avg)

