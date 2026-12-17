import random
n = random.randint(1, 100)
a = 0
while a < 7:
    try:
        s = int(input(f"请输入数字(还剩{7-a}次)："))
    except ValueError:
        print("请输入一个有效的数字")
        continue
    if s == n:
        print("正确")
        break
    elif s > n:
        print("太大")   
        a = a + 1
    else:
        print("太小")
        a = a + 1       
else:
    print("正确答案为：",n)