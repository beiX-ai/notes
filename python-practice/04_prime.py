try:
    n = int((input(f"请输入一个整数：")))
    if n < 2:
        print(f"{n} 不是质数")
    else:
        for i in range(2, n):
            if n % i == 0: 
                print(f"{n} 不是质数")
                break
        else:
            print(f"{n} 是质数")
except ValueError:
    print("请输入一个有效的数字")