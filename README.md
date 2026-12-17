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

- [Python 基础笔记](学习笔记/python-learning.md) —— 变量、条件、循环、函数与参数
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

## 日常提交

```powershell
cd E:\Learn\notes
git add -A
git commit -m "说明这次做了什么"
git push
```
