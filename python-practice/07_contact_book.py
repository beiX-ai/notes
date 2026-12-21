contacts = []

def add_contact(name, phone):
    contact = {'name': name, 'phone': phone}
    contacts.append(contact)

def show_contacts():
    if not contacts:
        print("暂无联系人")
        return
    for i, contact in enumerate(contacts):
        print(f"{i + 1}. {contact['name']} - {contact['phone']}")

def delete_contact(index):
    ind = index - 1
    if 0 <= ind < len(contacts):
        deleted_contact = contacts.pop(ind)
        print(f"已删除 {index}.{deleted_contact['name']} - {deleted_contact['phone']} ")
    else:
        print("没有找到联系人。")

def find_contact(name):
    found_contacts = [contact for contact in contacts if contact['name'] == name]
    if not found_contacts:
        print("没有找到联系人")
        return
    for i, contact in enumerate(found_contacts):
        print(f"{i + 1}. {contact['name']} - {contact['phone']}")

def update_contact(index, phone=None):
    ind = index - 1
    if 0 <= ind < len(contacts):
        if phone:
            contacts[ind]['phone'] = phone
        print(f"已修改：{index}.{contacts[ind]['name']} - {contacts[ind]['phone']}")
    else:
        print("输入的编号无效。")

while True:
    cmd = input("命令:").strip()
    if not cmd:
        continue
    if cmd == "add":
        print("用法:add 内容")
    elif cmd.startswith("add "):
        try:
            _, name, phone = cmd.split(maxsplit=2)
            add_contact(name, phone)
            print(f"已添加: {len(contacts)}. {name} - {phone}")
        except ValueError:
            print("请输入姓名和手机号码")
    elif cmd == "list":
        show_contacts()
    elif cmd.startswith("del "):
        _, num = cmd.split(maxsplit=1)
        try:
            n = int(num)
        except ValueError:
            print("请输入编号数字")
            continue
        delete_contact(n)
    elif cmd.startswith("find "):
        _, name = cmd.split(maxsplit=1)
        find_contact(name)
    elif cmd.startswith("update "):
        _, details = cmd.split(maxsplit=1)
        try:
            index_str, phone = details.split(maxsplit=1)
            index = int(index_str)
            update_contact(index, phone)
        except ValueError:
            print("请输入编号和手机号码")

    elif cmd == "quit":
        print("再见")
        break
    else:
        print("未知命令")