# 开发一个教务管理系统，在该系统中可以维护和管理学员的成绩信息，具体需求如下:
# 1.添加学生信息:根据提示录入学生姓名、语文、数学、英语成绩，录入完成保存到系统中。
# 2.修改学生信息:要求输入要修改的学生姓名，然后再提示输入语文、数学、英语成绩，输入完成后修改学员信息。
# 3.删除学生信息:要求输入要删除的学生姓名，根据姓名删除学生信息。
# 4.查询学生信息:要求输入要查询的学生姓名，根据姓名查询学生信息并输出。
# 5.列出所有学生:遍历所有学生信息并输出。
# 6.统计班级成绩:统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学
# 员姓名。
#7.退出系统

menu="""
##########################################################################################
#1.添加学生信息 2.修改学生信息 3.删除学生信息 4.查询学生信息 5.列出所有学生 6.统计班级成绩 7.退出系统 ###
#                                       1.请选择要执行的操作(1-7):                                
#                                       2.请输入学生姓名:
#                                       3.请输入语文成绩:
#                                       4.请输入数学成绩:
#                                       5.请输入英语成绩:
#                                       添加【李思】成功
##########################################################################################                                
# 1，漆加学生信息2，修改学生信息3，删除学生信息4，查询学生信息5.列出所有学生 6，统计班级成绩7.退出系统       
##########################################################################################
"""
print("欢迎使用教务系统")
student_information = {}
#执行的具体操作
while True:
    print(menu)
    choice = input("请选择要执行的操作(1-7):")
    match choice:
        case "1": #1.添加学生信息
            student_name = input("请输入学生名字:")
            student_Chi = float(input("请输入语文成绩:"))
            student_Math = float(input("请输入数学成绩:"))
            student_Eng = float(input("请输入英语成绩:"))
            #如果商品存在，则不执行添加
            if student_name in student_information:
               print("该学生已存在，请重新选择")
            else:
                student_information[student_name] = {"Chi" : student_Chi, "Math" : student_Math, "Eng" : student_Eng}
                print(f"添加【{student_name}】成功")
        case "2":  # 2.修改学生信息
            student_name = input("请输入学生姓名:")
            if student_name not in student_information:
                print("未查询到该学生,请检查后重试")
                continue
            else:
                student_Chi = float(input("请输入语文成绩:"))
                student_Math = float(input("请输入数学成绩:"))
                student_Eng = float(input("请输入英语成绩:"))
                student_information[student_name] = {"Chi": student_Chi, "Math": student_Math,"Eng": student_Eng}
                print("已修改信息完毕")
        case "3": #删除学生信息
            student_name = input("请输入学生姓名:")
            if student_name not in student_information:
                print("未查询到该学生,请检查后重试")
                continue
            else:
                del student_information[student_name]
                print("删除成功")
        case "4": #查询学生信息
            student_name = input("请输入学生姓名:")
            if student_name not in student_information:
                print("未查询到该学生,请检查后重试")
                continue
            else:
                    student_scores = student_information[student_name]
                    print(f"学生姓名：{student_name}，语文成绩:{student_scores['Chi']}, 数学成绩:{student_scores['Math']}, 英语成绩:{student_scores['Eng']}")
        case"5": #所有学生名字
            if not student_information:
                print("暂无学生信息，无法统计！")
            for student_name in student_information.keys():
                print(f"学生姓名:{student_name}",end = "  ")
        case "6": #统计班级成绩:统计班级语文、数学、英语成绩的最高分、最低分、平均分，以及语文、数学、英语最高分和最低分的学员姓名。
            # 1. 先防报错：如果还没录学生，直接提示退出
            if not student_information:
                print("暂无学生信息，无法统计！")
            else:
                # 2. 外层循环：一次只搞定一科
                for subject in ["Chi", "Math", "Eng"]:
                    max_score = -1
                    min_score = 1000
                    max_name = ""
                    min_name = ""
                    total_score = 0

                    # 3. 内层循环：遍历所有学生，取出当前这一科的成绩
                    for name, scores in student_information.items():
                        score = scores[subject]
                        total_score += score
                        if score > max_score:
                            max_score = score
                            max_name = name
                        if score < min_score:
                            min_score = score
                            min_name = name
                    avg_score = total_score / len(student_information)
                    print(
                        f"【{subject}】最高分: {max_score}({max_name}) | 最低分: {min_score}({min_name}) | 平均分: {avg_score:.2f}")

        case"7": #退出系统
            print("退出系统,欢迎您下次使用")
            break
        case _:
            print("非法操作,不支持")





