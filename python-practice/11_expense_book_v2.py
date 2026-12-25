# -*- coding: utf-8 -*-
import csv
from pathlib import Path

# 用 __file__ 定位脚本所在目录，避免“当前工作目录不同就找不到 expenses.csv”
BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "expenses.csv"

total = 0.0
by_category = {}

try:
    # encoding="utf-8" 与文件编码一致；newline="" 是 csv 模块读取时的推荐写法
    with open(CSV_FILE, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                # CSV 读出来的内容都是字符串，金额要转成数字才能相加
                # float() 既能解析整数，也能解析小数
                amount = float(row["amount"])
            except KeyError:
                # 表头里没有 amount 列时，row["amount"] 会抛出 KeyError
                print(f"第 {reader.line_num} 行缺少 'amount' 字段，已跳过")
                continue
            except (ValueError, TypeError):
                # "abc"、空字符串等格式不对；缺失值可能是 None，会抛出 TypeError
                print(f"第 {reader.line_num} 行金额格式不对，已跳过")
                continue

            category = (row.get("category") or "").strip()
            if not category:
                # 用 get 读取分类：缺少 category 列或该格为空时给出提示，不直接崩溃
                print(f"第 {reader.line_num} 行缺少 'category' 字段，已跳过")
                continue

            # 只有解析成功、分类有效时才累加，避免把无效数据算进结果
            total += amount
            by_category[category] = by_category.get(category, 0.0) + amount
except FileNotFoundError:
    # 文件不存在时给出友好提示，而不是直接抛出 traceback
    print(f"找不到文件：{CSV_FILE}")
    print("请确认 expenses.csv 和脚本在同一个文件夹里")
else:
    # try 块没有发生 FileNotFoundError 时才执行汇总输出
    print(f"总支出: {total:.2f}")
    for category, amount in by_category.items():
        print(f"{category}: {amount:.2f}")
