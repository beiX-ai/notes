from models import Account
account = Account()
if __name__ == "__main__":
    while True:
        cmd = input("命令:").strip()
        if not cmd:
            continue
        if cmd == "add":
            print("用法:add 日期 类别 金额")
        elif cmd == "list":
            account.show()
        elif cmd == "sum":
            print(f"总金额: {account.sum()}")
        elif cmd.startswith("add "):
            try:
                _, date, category, amount = cmd.split(maxsplit=3)
                amount = float(amount)
                account.add(date, category, amount)
                print(f"已添加记录: {date} {category} {amount}")
            except ValueError:
                print("请输入正确的格式: add 日期 类别 金额")
        elif cmd == "quit":
            print("退出记账本")
            break
        else:
            print("未知命令")