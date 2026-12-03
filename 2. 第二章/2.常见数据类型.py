#常见数据类型: type() 获取指定的字面量或变量类型
#整数(int)
#浮点数/小数(float)
#布尔(bool)
#字符串(str)
#空值(None Type)
# 1. 通过type() 语句得到数据的类型，具体语法为: type（要查看的类型）
print(type("hello")) #str
print(type(10)) #int
print(type(3.14)) #float
print(type(True)) #bool
print(type(None)) #NoneType
# 2. isinstance()检查数据是否属于指定类型，返回的是一个bool值，具体语法为：isinstance（数据，类型）
num = 5.0
print(num)
print(isinstance(num , int)) #False
print(isinstance(num , float)) #True
print(isinstance(num , bool)) # False

#字符串
#定义字符串的三种方式
s1 = "hello" #双引号定义
s2 = 'hello' #单引号定义
s3 = """
    冀涵宇要坚持学习
    武装自己的大脑
    学技术加油
""" #三引号定义
print(s1)
print(s2)
print(s3)
print(type(s1))
print(type(s2))
print(type(s3))

#定义字符串 -----> It's very good
#转译字符：\' \" \n \t
msg = 'It\'s very good '
print(msg)
msg2 = "It's very good "
print(msg2)
msg3 = " hello的意思是\"你好\""
print(msg3)
msg4 = "冀涵宇要坚持学习\n武装自己的大脑\n学技术加油!" # \n 是换行
print(msg4)
msg5 = "\t冀涵宇要坚持学习\n\t武装自己的大脑\n\t学技术加油!" #\t 增加缩进，相当于按了tab
print(msg5)

#字符串的拼接（只能拼接str类型）
s1 = "人生苦短" "我用python"
print(s1)
msg1 = "人生苦短"
msg2 = "我用python"
print("鬼叔说：" + msg1 + " , " + msg2)

#练习： -----> str(int) 将int类型转为str
name = "Jiii"
age = 24
pro = "建筑学"
hobby = "Python"
print("大家好，我是" + name +" , 今年" + str(age) + ", 学习的专业是" + pro + ", 爱好" + hobby )

#字符串的格式化------> 方式1： %
#通过 %占位符的形式完成字符串和变量的快速拼接。（其中 % 表示我要占的位，s表示将变量转化为字符串放入占位的位置）
name = "Jiii"
age = 24
pro = "建筑学"
hobby = "Python"
print("大家好，我是%s, 今年%s, 学习的专业是%s, 爱好%s" % (name, age, pro, hobby))

#字符串的格式化------> 方式2： f"内容{变量、表达式}" 企业开发中的推荐方式⭐
name = "Jiii"
age = 24
pro = "建筑学"
hobby = "Python"
print(f"大家好，我是{name}, 今年{age}, 学习的专业是{pro}, 爱好{hobby}")

