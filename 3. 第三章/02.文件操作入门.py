#读文件
#1.打开文件
# f = open("resource/test.txt","r",encoding="utf-8")
#2.读取文件文件: 方法1
# content = f.read() #读取所以文件
# print(content)

#2.读取文件文件: 方法2
# content_list = f.readlines()
# for line in content_list:
#     print(line,end= "")

#3.关闭文件
# f.close()


# # 写文件
# #1.打开文件
# f =open("resource/静夜思.txt","w",encoding="utf-8")
# #2.写入文件
# f.write("静夜思(李白)\n\n")
# f.write("床前明月光,\n")
# f.write("疑是地上霜,\n")
# f.write("举头望明月,\n")
# f.write("低头思故乡.\n")
#finally：
    # #3.关闭文件
    # f.close()

#================================释放资源正确的方式=====================

# # 写文件
# #1.打开文件
# f =open("resource/静夜思.txt","w",encoding="utf-8")
# #2.写入文件
# try:
#     f.write("静夜思(李白)\n\n")
#     f.write("床前明月光,\n")
#     f.write("疑是地上霜,\n")
#     f.write("举头望明月,\n")
#     f.write("低头思故乡.\n")
# finally:
#     #3.关闭文件
#     f.close()
#================================释放资源正确的方式（最佳推荐方式）=====================
# 推荐方式：with

# 写文件
# 1.打开文件
with open("resource/静夜思.txt", "w", encoding="utf-8") as f:
# 2.写入文件
    f.write("静夜思(李白)\n\n")
    f.write("床前明月光,\n")
    f.write("疑是地上霜,\n")
    f.write("举头望明月,\n")
    f.write("低头思故乡.\n")


