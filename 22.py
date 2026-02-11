
start = int(input("请输入起始值："))
end = int(input("请输入结束值："))

odd_count = 0
even_count = 0

for num in range(start, end + 1):
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f"奇数个数：{odd_count}")
print(f"偶数个数：{even_count}")