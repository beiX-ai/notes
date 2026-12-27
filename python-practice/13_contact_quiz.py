contacts = {}
def add_contact(name, phone):
    if name in contacts:
        print("已存在")
        return 
    contacts[name] = phone
    print(f"已添加: {len(contacts)}. {name} - {phone}.")   

def show_contacts():
    if contacts:
        print("联系人列表:")
        for i, (name, phone) in enumerate(contacts.items(), start=1):
            print(f" {i}. {name} - {phone}")
    else:
        print("暂无联系人。")

def find_contact(name):
    if name in contacts:
        print(f"找到联系人: {name} - {contacts[name]}")
    else:
        print(f"联系人 {name} 不存在。")

def delete_contacts(names):
    deleted_count = 0
    for name in names:
        if name in contacts:
            del contacts[name]
            deleted_count += 1
            print(f"已删除: {name}")
        else:
            print(f"联系人 {name} 不存在。")
    print(f"已删除 {deleted_count} 个联系人。")

while True:
    print("\n请选择操作:")
    print("1. 添加联系人")
    print("2. 删除联系人")
    print("3. 显示联系人列表")
    print("4. 查找联系人")
    print("5. 退出")

    choice = input("请输入操作编号: ").split()

    if choice == ['1']:
        name = input("请输入联系人姓名: ")
        phone = input("请输入联系人电话: ")
        add_contact(name, phone)
    elif choice == ['2']:
        name = input("请输入要删除的联系人姓名: ")
        delete_contacts([name])
    elif choice == ['3']:
        show_contacts()
    elif choice == ['4']:
        name = input("请输入要查找的联系人姓名: ")
        find_contact(name)
    elif choice == ['5']:
        print("退出通讯录。")
        break
    else:
        print("无效的操作编号，请重新选择。")
    