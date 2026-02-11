a = int(input("请输入你的分数："))
if 0 <= a <= 100:
    if 90 <= a <= 100:
        print("优秀")
    elif 80 <= a <= 89:
        print("良好")
    elif 70 <= a <= 79:
        print("中等")
    elif 60 <= a <= 69:
        print("及格")
    else:
        print("不及格")
else:
    print("输入的分数不合法，请输入0-100之间的整数。")