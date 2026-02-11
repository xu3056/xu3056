import random
random_num=random.randint (1,100)
while True:
    a_num = int(input("请输入一个数:"))
    if a_num > random_num:
        print("猜大了")
    elif a_num < random_num:
        print("猜小了")
    else:
        print("猜对了")
        break




