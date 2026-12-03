#字面量=怎么写；；变量=怎么存
#字面量的写法
print(100)#整数(int)
print(3.14)#浮点数/小数(float)
print(True)#布尔(bool)
print(False)#布尔(bool)
print("Hello,Jiii")#字符串(str)
print("-----------")#字符串(str)
print(None)#空值(None Type)

#布尔类型本质也是整数类型(Ture=1;False=0)
print(True+1)#2
print(False-1)#-1

#变量：程序中用来储存单个数据的容器（空间），通常把经常发生变化的数据存储在变量中
#定义格式：变量名=变量的值；num=1114.1
#python是动态类型语言，一个变量是可以存储不同类型的数据的（但在项目开发中，推荐变量只存储一种类型的数据）

num = 1114.1
print(num)

num = num + 1
print(num)

#b站播放量案例：
#课程基础播放量为：20.7万
#每月新增播放量：50万
#请输出未来两个月的播放总量？
base = 20.7#课程基础播放量
incr = 50#每月新增播放量
print("未来第一个月的播放总量:",base + incr)
print("未来第二个月的播放总量:",base + incr*2)
#案例升级版
base , incr = 20.7 , 50
print("未来第一个月的播放总量:",base + incr)
print("未来第二个月的播放总量:",base + incr*2)


#标识符 是程序员在代码中为变量，函数，类等元素所起的名字
#1.只能包含字母（a-z，A-Z）,数字（0-9），下划线（--）
#2.不能以数字开头
#3.不能使用关键字：True，False， None， and，or，if， else， elif， for， while等
#4.严格区分大小写，比如：age，Age，AGE是三个变量

#命名规范(变量)：
#1.见名知意；eg：name、age，color
#2.多个部分使用下划线连接；eg：update_time, my_name, user_first_name
#3.英文字母全小写

#案例：1.现有两个变量，分别为:a=10，b = 20，现需要将这两个变量值交换，然后输出到控制台。
a , b = 10 , 20
c = a # c = 10
a = b # a = 20
b = c # b = 10
print(a , b )

#练习：现有三个变量，分别为:a= 100,b = 200,c= 300,现需要将这三个变量值进行交换，将a,b,c的值分别赋值给c，a，b，并将其输出到控制台。
a , b , c = 100 , 200 , 300
d = a #d = 100
e = b #e = 200
b = c #b=300
a = e #a=200
c = d #c=100
print(a , b , c)

#常见数据类型:
#整数(int)
#浮点数/小数(float)
#布尔(bool)
#字符串(str)
#空值(None Type)
# 1. 通过type() 语句得到数据的类型，具体语法为: type（要查看的类型）
print(type("hello"))
print(type(10))
print(type(3.14))