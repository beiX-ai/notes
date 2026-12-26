# notes —— my Python & AI learning notes

学习过程中的笔记、练习代码和配图，全部按主题分类存放。

## 目录结构

```text
notes/
├── python-practice/     # Python 练习脚本（.py）
├── 学习笔记/             # 学习笔记（.md）
├── 图片/                # 笔记配图（.svg / .png）
├── 我的开发环境清单.md    # 本机环境与工具记录
├── README.md            # 本文件
└── .gitignore / LICENSE
```

## 学习笔记

- [Python 基础笔记](学习笔记/python-learning.md) —— 变量、条件、循环、函数、字符串、列表/元组、dict/set、推导式与排序、文件读写、异常
- [AI 认知笔记（W1）](学习笔记/W1_AI认知笔记.md)
- [Git 三区笔记](学习笔记/git三区笔记.md)
- [技术笔记：Git 和 Python 踩坑（W1）](学习笔记/技术笔记_W1_Git和python踩坑.md)

## 练习脚本

| 文件 | 内容 |
|---|---|
| [01_temperature.py](python-practice/01_temperature.py) | 摄氏/华氏温度转换（含输入校验） |
| [02_guess_number.py](python-practice/02_guess_number.py) | 猜数字小游戏 |
| [03_multiplication_table.py](python-practice/03_multiplication_table.py) | 九九乘法表 |
| [04_prime.py](python-practice/04_prime.py) | 判断一个数是不是质数 |
| [04_prime_list.py](python-practice/04_prime_list.py) | 打印 1～100 的质数 |
| [04_calculator_func.py](python-practice/04_calculator_func.py) | 用函数拆分的四则运算计算器 |
| [练习.py](python-practice/练习.py) | 一元二次方程求解 |
| [练习1.py](python-practice/练习1.py) | 任意多参数乘积 `mul()` |
| [05_word_count.py](python-practice/05_word_count.py) | 统计文本词频（忽略大小写和标点） |
| [06_todo_cli.py](python-practice/06_todo_cli.py) | 命令行待办（增删查） |
| [07_contact_book.py](python-practice/07_contact_book.py) | 通讯录 v1（列表 + 字典） |
| [08_contact_book_v2.py](python-practice/08_contact_book_v2.py) | 通讯录 v2（dict 按姓名查、set 查重手机号） |
| [09_score_rank.py](python-practice/09_score_rank.py) | 成绩排名（列表推导 + sorted） |
| [10_expense_book.py](python-practice/10_expense_book.py) | 记账本 v1（读 CSV、求和、分类汇总） |
| [11_expense_book_v2.py](python-practice/11_expense_book_v2.py) | 记账本 v2（异常处理、友好提示） |
| [12_contact_book_v3.py](python-practice/12_contact_book_v3.py) | 通讯录 v3（JSON 持久化） |
| [lian.py](python-practice/lian.py) | 异常处理练习：字符串数值求和 |
| [expenses.csv](python-practice/expenses.csv) | 记账本示例数据 |
| [contacts.json](python-practice/contacts.json) | 通讯录 v3 数据文件（初始为空） |

## 日常提交

```powershell
cd E:\Learn\notes
git add -A
git commit -m "说明这次做了什么"
git push
```
