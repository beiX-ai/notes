import json
import os
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "config.json"

try:
    with open(DATA_FILE, encoding="utf-8") as f:
        config = json.load(f)
except FileNotFoundError:
    config = {}
except json.JSONDecodeError:
    print("config.json 格式不对，请检查")
    config = {}
except UnicodeDecodeError:
    print("config.json 编码不是 UTF-8")
    config = {}

if not isinstance(config, dict):
    print("config.json 顶层必须是 {...} 对象，本次先用空配置")
    config = {}

def save_config():
    # 先写临时文件，再整体替换，避免写到一半把 config.json 写坏
    tmp_file = DATA_FILE.with_suffix(".json.tmp")
    with open(tmp_file, "w", encoding="utf-8") as f:
        json.dump(config, f, ensure_ascii=False, indent=4)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_file, DATA_FILE)

def show_config():
    print(config)

def set_config(key, value):
    key = key.strip()
    value = value.strip()
    if not key:
        print("配置项名称不能为空")
        return

    keys = key.split(".")
    if any(not part for part in keys):
        print("配置项名称格式不对，例如: api.timeout")
        return

    target = config
    for k in keys[:-1]:
        if k not in target or not isinstance(target[k], dict):
            print(f"配置项不存在或不是字典: {k}")
            return
        target = target[k]

    last = keys[-1]
    if last not in target:
        print(f"配置项不存在，请检查名称: {key}")
        return
    if isinstance(target[last], dict):
        print("这是配置分组，请写到具体字段，例如 api.timeout")
        return

    old_value = target[last]

    # 按原来的值类型转换，避免把数字配置存成字符串
    if isinstance(old_value, bool):
        lowered = value.lower()
        if lowered == "true":
            value = True
        elif lowered == "false":
            value = False
        else:
            print("这个配置项需要 true 或 false")
            return
    elif isinstance(old_value, int):
        try:
            value = int(value)
        except ValueError:
            print("这个配置项需要整数")
            return
    elif isinstance(old_value, float):
        try:
            value = float(value)
        except ValueError:
            print("这个配置项需要数字")
            return

    if key == "api.timeout" and value <= 0:
        print("api.timeout 必须大于 0")
        return

    target[last] = value
    save_config()
    print("修改已保存")

while True:
    print("1. 显示配置")
    print("2. 设置配置")
    print("3. 退出")
    choice = input("请选择操作: ").strip()
    if choice == "1":
        show_config()
    elif choice == "2":
        key = input("请输入配置项名称: ")
        value = input("请输入配置项值: ")
        set_config(key, value)
    elif choice == "3":
        print("再见")
        break
    else:
        print("无效选择，请输入 1/2/3")
