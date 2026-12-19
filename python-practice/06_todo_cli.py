tasks = []

def add(text):
    task = {"text": text, "done": False}
    tasks.append(task)
   
def show():
    if not tasks:
        print("暂无待办")
        return
    for i, task in enumerate(tasks):
        status = "x" if task["done"] else " "
        print(f"{i + 1}. [{status}] {task['text']}")

def done(index):
    ind = index - 1
    if 0 <= ind < len(tasks):
        tasks[ind]["done"] = True
        print(f"已完成：{index}. {tasks[ind]['text']}")
    else:
        print("没有这个编号")

def dele(index):
    ind = index - 1
    if 0 <= ind < len(tasks):
        deleted_task = tasks.pop(ind)
        print(f"已删除：{index}. {deleted_task['text']}")
    else:
        print("没有这个编号")

while True:  
    cmd = input("命令:").strip()
    if not cmd:
        continue
    if cmd == "add":
        print("用法:add 内容")
    elif cmd.startswith("add "):
        _, text = cmd.split(maxsplit=1)
        add(text)
        print(f"已添加：{len(tasks)}. {text}")
    elif cmd == "list":
        show()
    elif cmd.startswith("done "):
        _, num = cmd.split(maxsplit=1)
        try:
            n = int(num)
        except ValueError:
            print("请输入编号数字")
            continue
        done(n)
        
    elif cmd.startswith("del "):
        _, num = cmd.split(maxsplit=1)
        try:
            n = int(num)
        except ValueError:
            print("请输入编号数字")
            continue
        dele(n)
        
    elif cmd == "quit":
        print("再见")
        break
    else:
        print("未知命令")