contacts = {}

def add_contact(name, phone):
    # 字典的 key 是姓名，天然不允许重复；这里显式提示，避免悄悄覆盖原联系人
    if name in contacts:
        print(f"联系人 {name} 已存在")
        return
    # set 会自动去掉重复的手机号，集合里只保留不重复的号码
    # 用 set 判断这个手机号是否已经被其他联系人使用
    if phone in set(contacts.values()):
        print(f"手机号码 {phone} 已存在")
        return
    contacts[name] = phone
    print(f"已添加: {len(contacts)}.{name} - {phone}")
    
def show_contacts():
    if not contacts:
        print("暂无联系人")
        return
    for i, (name, phone) in enumerate(contacts.items()):
        print(f"{i + 1}. {name} - {phone}") 

def delete_contact(name):
    if name in contacts:
        del contacts[name]
        print(f"已删除联系人: {name}")
    else:
        print("没有找到联系人。")

def find_contact(name):
    if name in contacts:
        print(f"找到联系人: {name} - {contacts[name]}")
    else:
        print("没有找到联系人")

def update_contact(name, phone=None):
    # 先确认联系人存在，避免后面的校验对不存在的 key 做处理
    if name not in contacts:
        print("没有找到联系人。")
        return
    # phone 默认是 None，表示命令里没有给新号码；判断要用 is None
    # 不能写 phone in None：None 不是容器，会报 TypeError
    if phone is None:
        print("用法: update 姓名 新手机号")
        return
    # 允许保留自己原来的号码；只有换成别的号码时，才检查是否和其他人重复
    if phone != contacts[name] and phone in set(contacts.values()):
        print(f"手机号 {phone} 已存在")
        return
    contacts[name] = phone
    print(f"已修改：{name} - {phone}")

while True:
    cmd = input("命令:").strip()
    if not cmd:
        continue
    if cmd == "add":
        print("用法:add 姓名 手机号码")
    elif cmd == "del":
        # 只输入 del 时直接提示用法，避免落入下面的“未知命令”
        print("用法: del 姓名")
    elif cmd == "find":
        print("用法: find 姓名")
    elif cmd == "update":
        print("用法: update 姓名 新手机号")
    elif cmd.startswith("add "):
        try:
            _, name, phone = cmd.split(maxsplit=2)
            # 解析成功后真正调用添加函数；重复姓名/号码由函数内部统一检查
            add_contact(name, phone)
        except ValueError:
            # 输入不够三个部分（如只输入了“add 张三”）时 split 解包会失败
            print("请输入姓名和手机号码")
    elif cmd == "list":
        show_contacts()
    elif cmd.startswith("del "):
        _, name = cmd.split(maxsplit=1)
        delete_contact(name)
    elif cmd.startswith("find "):
        _, name = cmd.split(maxsplit=1)
        find_contact(name)
    elif cmd.startswith("update "):
        parts = cmd.split(maxsplit=2)
        if len(parts) < 2:
            print("请输入联系人姓名")
            continue
        name = parts[1]
        phone = parts[2] if len(parts) > 2 else None
        update_contact(name, phone)
    elif cmd == "quit":
        print("再见")
        break
    else:
        print("未知命令")
