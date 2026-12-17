def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return None      # 或 raise ValueError("除数不能为 0")
    return a / b
while True:
    expr = input("输入算式（如 3 + 4）,q 退出：").strip()
    if expr == "q":
        break
    parts = expr.split()            # "3 + 4" → ["3", "+", "4"]
    if len(parts) != 3:
        print("格式不对,示例:3 + 4")
        continue
    try:
        a = float(parts[0])
        b = float(parts[2])
    except ValueError:
        print("请输入数字")
        continue
    op = parts[1]
    if op == "+":
        result = add(a, b)
    elif op == "-":
        result = sub(a, b)
    elif op == "*":
        result = mul(a, b)
    elif op == "/":
        result = div(a, b)
        if result is None:
            print("除数不能为 0")
            continue
    else:
        print("不支持的运算符")
        continue
    print(f"{a} {op} {b} = {result}")