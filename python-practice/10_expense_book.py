# -*- coding: utf-8 -*-
import csv
from pathlib import Path

# 为什么不能直接写 open("expenses.csv")？
# 相对路径 "expenses.csv" 是按“当前工作目录”找文件的，不是按脚本所在目录。
# 例如在 VS Code 里从 C:\Users\Admin（无密码）运行本脚本时，
# Python 会去找 C:\Users\Admin（无密码）\expenses.csv，所以之前报 FileNotFoundError。
# 用 __file__ 先取得本脚本的路径，再取它所在的文件夹，拼出 CSV 的绝对路径；
# 这样无论从哪个目录运行脚本，都能找到同目录下的 expenses.csv。
BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "expenses.csv"

total = 0.0
by_category = {}

# utf-8 与文件编码一致；newline="" 是 csv 模块读取时的推荐写法
with open(CSV_FILE, "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # CSV 读出来的内容都是字符串，金额要先转换成浮点数才能相加
        amount = float(row["amount"])
        total += amount

        category = row["category"]
        # 用字典做分类汇总；第一次遇到某个分类时 get 返回 0.0
        by_category[category] = by_category.get(category, 0.0) + amount

print(f"总支出: {total:.2f}")
for category, amount in by_category.items():
    print(f"{category}: {amount:.2f}")
