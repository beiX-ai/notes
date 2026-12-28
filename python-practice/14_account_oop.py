class Account:
    def __init__(self):
        self.records = []
    
    def add(self,date,category,amount):
        self.records.append((date,category,amount))

    def show(self):
        for record in self.records:
            print(record)

    def sum(self):
        total = 0
        for record in self.records:
            total += record[2]
        return total
    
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
            total = account.sum()
            print(f"总金额: {total}")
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