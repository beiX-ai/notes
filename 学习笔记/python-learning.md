# 一、int/float/str/bool 转换

1.==`int()`==表示数据类型为整数                                                 如：`int('2')=2、int(2)=2、int(2.5)=2、int('2.5')` 会报 `ValueError`——字符串 `“2.5”` 不能直接转 `int`，得 `int(float('2.5'))`

2.==`float()`==表示数据类型为浮点数,浮点数不是精确小数，而是**用有限位数近似表示**。所以会出现：

`0.1 + 0.2`

结果可能是 `0.30000000000000004`

Python 浮点数保留小数默认不是简单“四舍五入”，而是“五成双”，还叠加浮点误差:`2.675` 在二进制浮点里实际可能存成 `2.674999999...`，它本来就没到 2.675，所以保留两位变成 `2.67`

如：`float('3.5')=3.5、float(3.5)=3.5、float(3)=3.0`

3.==`str()`==表示数据类型为字符串                               如：`str(a)='a'、str('a')='a'、str(4)='4'、str('中文')='中文'`

4.==`bool()`==表示数据类型为布尔值，布尔值的结果只有`True`或`False`，`and`、`or`、`not` 是逻辑运算符：

`print(True and False)=False、print(True or False)=True、print(not True)= False`

Python 里很多值能转成布尔值：

`bool(0)=False、bool("")=False、bool([])=False、bool(None)=False、bool(1)=True、bool("abc")=True、``bool('0')` 是 `True`——非空字符串都是真，不是“0 就假”

# 二、while 和 for

1.==`while`==是只要条件满足，就不断循环，条件不满足时退出循环。

2.==`for x in ...`==循环就是把每个元素代入变量x，然后执行。

3.两者的区别在，==`for x in ...`==的变量一般是预定好的有限的，==`while`==则是预定好界限然后等变量自己到界限。`for x in ...`：遍历一个**可迭代对象**（range`、列表、字符串），用来“对每个元素做同样的事”，次数通常事先知道；`while`：**每次循环前重新检查条件**，只要条件为真就继续，用来“不知道要跑几次、只知道什么时候停”（比如猜数字：到猜中或次数用完才停）。

4.提醒：`while` 里要有东西让条件最终变 `False`，否则死循环。

# 三、if/elif/else

==`if`== 从上往下逐个判断，命中一个就不再看后面的 `elif`；写错条件范围（比如年龄判断 `>= 18` 和 `>= 60` 顺序反了）会让后面的分支永远走不到。

# 四、break/continue/else

1.**`n` 是字符串**

  `n = input(...).strip().upper()`，`input()` 返回字符串，`n` 没转成 `int`，后面 `range(2, n)` 会报错，而且不是 `ValueError`，是 `TypeError`，**`break` 后面的 `print` 永远执行不到**

2.`if n % i == 0:`
      `break`
      `print(f"{n} 是质数")`

  `break` 会直接跳出循环，后面的 `print` 是死代码。

3.**`else` 放错位置**

「`for/while...else` 的 `else` 在循环**没有被 `break` 打断**、正常结束时执行」；`if...else` 也是正常用法，关键只是别让 `else` 缩进对错了块。

4.**没有处理 `n < 2`**

`0、1` 和负数都不是质数。`range(2, n)` 对 `n <= 2` 不会执行循环，需要单独判断。

5.**`.upper()` 没必要**

输入的是数字，转大写没有意义；如果输入 `"abc"` 也照样报错，交给 `int()` 处理即可。

6.`continue`它只跳过本轮剩下的语句、进入下一轮循环，而 `break`直接跳出整个循环。

7.**嵌套循环里 `break` 只跳最内层**：比如质数判断里跳出的是 `for i`，`for n` 还会继续下一轮。

# 五、函数

1.`abs（）`是绝对值，`abs()`有且仅有1个参数

2.`max()`为最大值，`max()`可以接收任意多个参数

3.`int()`是整数

4.可以把函数名赋给一个变量，相当于给这个函数起了一个“别名”：

```plain
>>> a = abs # 变量a指向abs函数
>>> a(-1) # 所以也可以通过a调用abs函数
1
```

5.`bin()` / `oct()` / `hex()` 只接受整数，返回的是字符串，不是数字本身：

| 函数       | 作用    | 例子                     |
| -------- | ----- | ---------------------- |
| `bin(x)` | 转二进制  | `bin(10)` → `'0b1010'` |
| `oct(x)` | 转八进制  | `oct(10)` → `'0o12'`   |
| `hex(x)` | 转十六进制 | `hex(10)` → `'0xa'`    |

6. 参数

位置参数：位置参数是“传参方式”，一个必选参数可以按位置传，也可以按关键字传；一个位置参数可能有默认值，所以不一定必选。

必选参数：是必须选的参数，是没有默认值、必须由调用者提供的参数。

默认参数：可以改变，不改变时有默认值的参数。默认参数必须指向不变对象！用 `None` 作为“没有传值”的标志。

可变参数：也叫可变位置参数，指传入的参数个数是可变的，可变参数可以是空的也可以有多个。多给的位置参数都装这里。使用时在前面加 `*`！

命名关键字参数：**必须用关键字说的特殊要求**，不能靠位置。命名关键字参数可以有默认值。调用时只能用 `参数名=值` 的方式传，不能按位置传，不设置默认值时必须传。前面没有可变参数时，要有一个单独的`,*,`。

关键字参数：也叫可变关键字参数，只有前面没有对应参数名的关键字参数，才会进入，起作用的是 `**`。如果调用时手里已经有一个字典，也可以用 `**` 拆开传进去。`**` 适合接收可扩展的配置。

参数定义的顺序必须是：必选参数、默认参数、可变参数、命名关键字参数和关键字参数。

| 类型      | 定义写法                  | 作用                    |
| ------- | --------------------- | --------------------- |
| 必选参数    | `def f(a, b)`         | 调用时必须给值               |
| 默认参数    | `def f(a, b=2)`       | 不传就用默认值               |
| 可变参数    | `def f(*args)`        | 收集任意多个位置参数，`args` 是元组 |
| 命名关键字参数 | `def f(*, city, job)` | 只能按名字传，名字固定           |
| 关键字参数   | `def f(**kw)`         | 收集任意多个关键字参数，`kw` 是字典  |

实际使用时可以这样选：

- 必须有 → 必选参数
- 可选且有合理默认值 → 默认参数
- 数量不定的一串值 → `*args`
- 一两个固定配置项，要求调用方明确写名字 → 命名关键字参数
- 各种可扩展配置 → `**kw`

## 例子：order() 参数传递图

```python
def order(main, drink='可乐', *sides, spicy=False, **notes):
    print(f"主食={main}")
    print(f"饮料={drink}")
    print(f"加菜={sides}")
    print(f"辣={spicy}")
    print(f"备注={notes}")

order('米饭', '果汁', '薯条', '沙拉', spicy=True, coupon='A', address='家')
```

![函数参数传递图：order()](../图片/函数参数绑定图.svg)

输出及类型：

| 输出                                   | 类型          | 来自哪个参数                          |
| ------------------------------------ | ----------- | ------------------------------- |
| `主食=米饭`                              | `str`（字符串）  | 必选参数 `main`                     |
| `饮料=果汁`                              | `str`（字符串）  | 默认参数 `drink`（覆盖默认值 `'可乐'`）      |
| `加菜=('薯条', '沙拉')`                    | `tuple`（元组） | 可变位置参数 `*sides`（收成元组）           |
| `辣=True`                             | `bool`（布尔值） | 命名关键字参数 `spicy`（必须用 `spicy=` 传） |
| `备注={'coupon': 'A', 'address': '家'}` | `dict`（字典）  | 关键字参数 `**notes`（收成字典）           |

> 图里右侧每行都标出了输出的类型：`str`、`tuple`、`bool`、`dict`。

7.函数为什么要「一件事只做一件事」？

**一个函数应该只负责一个明确职责**，不要试图一次做很多事。一个函数负责很多事，会有这些麻烦：**没法复用**、**没法单独测试**、**一改全改**、**不好找 bug**。判断标准：如果介绍一个函数时要说“它先……然后……再……”，那它多半做了好几件事。

# 六、字符串和编码

1.字符编码

| 字符  | ASCII    | Unicode           | UTF-8                      |
| --- | -------- | ----------------- | -------------------------- |
| A   | 01000001 | 00000000 01000001 | 01000001                   |
| 中   |          | 01001110 00101101 | 11100100 10111000 10101101 |

2.字符串

`ord()`函数获取字符的整数表示，即相应编码，通常是Unicode编码的，`chr()`函数把编码转换为对应的字符。

`str`是Python的字符串类型，`bytes`是字节串，他们在中文有更明显不同。

```
s = 'ABC'
b = b'ABC'
print(type(s))   # <class 'str'>
print(type(b))   # <class 'bytes'>
print(len(s))    # 3，3 个字符
print(len(b))    # 3，3 个字节
print(s[0])      # 'A'，字符串
print(b[0])      # 65，整数（字节值）
```

以Unicode表示的`str`通过`encode()`方法可以编码为指定的`bytes`，`bytes`通过`decode()`方法可以解码为指定的`str`。

`%`运算符就是用来格式化字符串的。在字符串内部，`%s`表示用字符串替换，`%d`表示用整数替换，有几个`%?`占位符，后面就跟几个变量或者值，顺序要对应好。如果只有一个`%?`，括号可以省略。有些时候，字符串里面的`%`是一个普通字符,这个时候就需要转义，用`%%`来表示一个`%`

| 占位符 | 替换内容   |
| --- | ------ |
| %d  | 整数     |
| %f  | 浮点数    |
| %s  | 字符串    |
| %x  | 十六进制整数 |

3.常用字符串方法表

`upper()` / `lower()`：转大写 / 小写

```
s = 'Hello Python'
print(s.upper())  # HELLO PYTHON
print(s.lower())  # hello python
print(s)          # Hello Python，原字符串没变 
print('ABC'.lower() == 'abc'.lower())  # True
```

`strip()`：去首尾空白

```
s = ' hello '
print(s.strip())    # 'hello'
print(s.lstrip())   # 'hello  '，只去左边
print(s.rstrip())   # '  hello'，只去右边
print('***hello***'.strip('*'))  # 'hello'
```

`split()`：按分隔符拆成列表

```
s = 'a,b,c'
print(s.split(','))      # ['a', 'b', 'c']
print('a b    c'.split())  # ['a', 'b', 'c']，不传参数按空白拆
print('a,b,c,d'.split(',', 2))  # ['a', 'b', 'c,d']
```

`join()`：把列表拼成字符串

```
parts = ['a', 'b', 'c']
print(','.join(parts))   # 'a,b,c'
print(''.join(parts))    # 'abc'
print('-'.join(parts))   # 'a-b-c'
print(','.join([1, 2, 3]))  # 会报错，整数不能直接 join
print(','.join(map(str, [1, 2, 3])))  # '1,2,3'
```

`replace()`：替换

```
s = 'I like cat, cat is cute'
print(s.replace('cat', 'dog'))      # I like dog, dog is cute 
print('cat cat cat'.replace('cat', 'dog', 2))     # dog dog cat
```

`find()`：查找位置,`find()` 找不到返回 `-1`；`index()` 找不到会报错。

```
s = 'hello python'
print(s.find('python'))  # 6，从 0 开始数
print(s.find('java'))    # -1，找不到
print(s.find('l'))       # 2，第一次出现的位置 
print(s.find('l', 3))    # 3，从索引 3 开始找
```

`count()`：统计次数

```
s = 'banana'
print(s.count('a'))   # 3
print(s.count('na'))  # 2
print(s.count('x'))   # 0 
print(s.count('a', 2, 5))  # 1  在索引 2 到 5 之间数,包括索引2但不包括索引5，即'nan'
```

`startswith()` / `endswith()`：判断开头 / 结尾

```
s = 'report.pdf'
print(s.startswith('report'))  # True
print(s.endswith('.pdf'))      # True
print(s.endswith('.txt'))      # False 
print('image.png'.endswith(('.jpg', '.png')))  # True，任意一个都行
```

`translate()`: 替换，本身不能直接手写“把 A 换成 B”，通常要配合 `str.maketrans()` 先生成映射表。

```
table = str.maketrans("abc", "123")
s = "aabbcc"
print(s.translate(table))   # 112233
```

`string.punctuation`：常用英文标点字符集合，常配合 `translate` 删除

```
import string
table = str.maketrans("", "", string.punctuation)
text = "Hello, world!"
print(text.translate(table))   # Hello world
```

补充：`sorted(...)`：排序，按`key`排

# 七、索引、切片、负索引

1.list

list，列表，是一种有序的集合，可以随时添加和删除其中的元素，用`[' ',' ',' ']`。`len()`函数可以获得list元素的个数。

list索引是从`0`开始的，如果要取最后一个元素，除了计算索引位置外，还可以用`-1`做索引，直接获取最后一个元素。

| 方法             | 作用            | 例子                             |
| -------------- | ------------- | ------------------------------ |
| `append(x)`    | 往 list 末尾追加元素 | `classmates.append('Adam')`    |
| `insert(i, x)` | 在位置 i 插入元素    | `classmates.insert(1, 'Jack')` |
| `pop()`        | 删除并返回末尾元素     | `classmates.pop()`             |
| `pop(i)`       | 删除并返回位置 i 的元素 | `classmates.pop(1)`            |

要把某个元素替换成别的元素，可以直接赋值给对应的索引位置。list里面的元素的数据类型也可以不同，list元素也可以是另一个list。list可以是一个二维或更多维数组

如果一个list中一个元素也没有，就是一个空的list，它的长度为0：

```plain
>>> L = []
>>> len(L)
0
```

2.tuple

tuple，元组，一旦初始化就不能修改，因为tuple不可变，所以代码更安全。

如果要定义一个空的tuple，可以写成`()`。定义一个只有1个元素的tuple时要加一个逗号`,`。Python在显示只有1个元素的tuple时，也会加一个逗号`,`，以免你误解成数学计算意义上的括号。

```plain
>>> t = (1,)
>>> t
(1,)
```

tuple 里的元素指向不变，但元素如果是 list，list 的内容可以改变。

```
L = ['a', 'b', 'c', 'd', 'e']
L[0]     # 'a'
L[-1]    # 'e'
L[1:3]   # ['b', 'c']  左闭右开
L[:2]    # ['a', 'b']
L[2:]    # ['c', 'd', 'e']
L[:]     # ['a', 'b', 'c', 'd', 'e']  复制一份
L[-2:]   # ['d', 'e']
L[::-1]  # ['e', 'd', 'c', 'b', 'a']  反转
```

# 八、dict 和 set

1.dict，字典，dictionary，使用键-值（key-value）存储，用`d[key]`寻找与key对应的值。

要避免key不存在的错误，有两种办法，一是通过`in`判断key是否存在，二是通过`get()`，如果key不存在，可以返回`None`，或者自己指定的value。用`pop(key)`删除key和对应的value。

dict的key必须是**不可变对象**，因为dict根据key来计算value的存储位置，如果每次计算相同的key得出的结果不同，那dict内部就完全混乱了。这个通过key计算位置的算法称为哈希算法（Hash）。要保证hash的正确性，作为key的对象就不能变。在Python中，字符串、整数等都是不可变的，因此，可以放心地作为key。而list是可变的，就不能作为key。

2.set

set是无序不重复的。set的原理和dict一样，同样不可以放入可变对象。

通过`add(key)`方法可以添加元素到set中，可以重复添加，但不会有效果；通过`remove(key)`方法可以删除元素；两个set可以做数学意义上的交集、并集等操作。

```plain
>>> s1 = {1, 2, 3}
>>> s2 = {2, 3, 4}
>>> s1 & s2
{2, 3}
>>> s1 | s2
{1, 2, 3, 4}
```

3.复盘：dict 用哈希表，查键平均 O(1)；list 按值查找要逐项比，O(n)

# 九、lambda 和 key 参数

1.列表生成式

写列表生成式时，把要生成的元素放到前面，后面跟`for`循环，就可以把list创建出来，for循环后面还可以加上if判断，列表生成式也可以使用两个变量来生成list。

```plain
>>> d = {'x': 'A', 'y': 'B', 'z': 'C' }
>>> [k + '=' + v for k, v in d.items()]
['y=B', 'x=A', 'z=C']
```

`for`前面的`if ... else`是表达式，而`for`后面的`if`是过滤条件，不能带`else`

2.sorted,排序，返回一个**新列表**，不修改原对象。`sorted()`函数可以接收一个`key`函数来实现自定义的排序，在`key`函数中可以使用`lambda`**匿名函数**。

反向排序，`reverse=True`

# 十、文件读写

1.读文件

使用Python内置的`open()`函数，传入文件名和标示符，标示符`'r'`表示读。如果文件不存在，`open()`函数就会抛出一个`IOError`的错误，如果文件打开成功，调用`read()`方法可以一次读取文件的全部内容，用一个`str`对象表示。调用`close()`方法关闭文件。

文件读写时都有可能产生`IOError`，一旦出错，后面的`f.close()`就不会调用。使用`try ... finally`来实现无论是否出错都能正确地关闭文件。`with open(...) as f:` 自动关闭文件。

```python
with open('/path/to/file', 'r') as f:
    print(f.read())
```

可以反复调用`read(size)`方法，每次最多读取size个字节的内容，调用`readline()`可以每次读取一行内容，调用`readlines()`一次读取所有内容并按行返回`list`。

如果文件很小，`read()`一次性读取最方便；如果不能确定文件大小，反复调用`read(size)`比较保险；如果是配置文件，调用`readlines()`最方便。

file-like Object不要求从特定类继承，只要写个`read()`方法就行；要读取二进制文件，比如图片、视频等等，用`'rb'`模式打开文件；要读取非UTF-8编码的文本文件，需要给`open()`函数传入`encoding`参数，UTF-8/GBK 编码不匹配是中文乱码/报错最常见原因

```plain
>>> f = open('/Users/michael/gbk.txt', 'r', encoding='gbk')
>>> f.read()
'测试'
>>> f = open('/Users/michael/gbk.txt', 'r', encoding='gbk', errors='ignore')
```

2.写文件

传入标识符`'w'`或者`'wb'`表示写文本文件或写二进制文件，**一定**要调用`close()`方法关闭文件。为避免忘记调用`close()`，**用`with`语句更保险**。

```plain
>>> f = open('/Users/michael/test.txt', 'w')
>>> f.write('Hello, world!')
>>> f.close()
with open('/Users/michael/test.txt', 'w') as f:
    f.write('Hello, world!')
```

写入特定编码的文本文件，要给`open()`函数传入`encoding`参数，将字符串自动转换成指定编码。以`'w'`模式写入文件时，如果文件已存在，会直接覆盖，可以传入`'a'`以追加（append）模式写入。

# 十一、常见异常类型

| 异常类型                | 含义        | 常见例子                     |
| ------------------- | --------- | ------------------------ |
| `TypeError`         | 类型不对      | `"1" + 1`、`len(123)`     |
| `ValueError`        | 值不对       | `int("abc")`、`float("")` |
| `NameError`         | 名字没定义     | 变量没赋值就用：`print(x)`       |
| `IndexError`        | 索引越界      | `[1, 2][5]`              |
| `KeyError`          | 字典键不存在    | `{"a": 1}["b"]`          |
| `AttributeError`    | 没有这个属性/方法 | `"abc".append("d")`      |
| `ZeroDivisionError` | 除以零       | `1 / 0`                  |
| `SyntaxError`       | 语法错误      | `if True print(1)`（少了冒号） |
| `IndentationError`  | 缩进错误      | `if True:` 下面的语句没有缩进     |
| `FileNotFoundError` | 文件找不到     | `open("不存在.txt")`        |

`SyntaxError` 和 `IndentationError` 是**代码运行前**就报的错；其他大多数是**运行到那一行**时才会触发；`FileNotFoundError` 是 `OSError` 的子类，也表示文件路径不对或文件不存在。

# 十二、面向对象编程

## （一）、类和函数的区别

1.类是创建实例的模板，而实例则是一个一个具体的对象，各个实例拥有的数据都互相独立，互不影响。

方法是与实例绑定的函数，和普通函数不同，方法可以直接访问实例的数据。

2.在Python中，实例的变量名如果以`__`开头，就变成了一个私有变量（private），只有内部可以访问，外部不能访问；Python 的 `__gender` 是**名字改写**，可以通过`_Student__gender`访问 `__gender`，不是绝对禁止外部访问；比如`_name`，这样的实例变量外部是可以直接访问的，但按照约定俗成的规定，当看到这样的变量时，意思就是，“虽然我可以被访问，但是，请把我视为私有变量，不要随意访问”。此时外部代码要获取对象使用例如`get_name`和`get_score`这样的方法，外部代码修改对象使用例如`set_score`方法。

```python
class Student(object):
    ...

    def get_name(self):
        return self.__name

    def get_score(self):
        return self.__score
    def set_score(self, score):
        self.__score = score
```

3. 

| 对比点   | 函数              | 类                       |
| ----- | --------------- | ----------------------- |
| 本质    | 一段可调用的逻辑        | 创建对象的模板                 |
| 使用方式  | `函数名(...)` 直接调用 | `类名(...)` 先实例化对象        |
| 有没有状态 | 通常没有自己的状态       | 对象可以保存属性，如 `name`、`age` |
| 包含内容  | 一段代码            | 属性 + 多个方法               |
| 主要回答  | “怎么做这件事”        | “这类东西长什么样、能干什么”         |

类里的方法本质上也是函数，只是挂在类/对象上，需要通过对象调用

## （二）、继承

1.当我们定义一个class的时候，可以从某个现有的class继承，新的class称为子类（Subclass），而被继承的class称为基类、父类或超类（Base class、Super class）。**子类会继承父类的方法；如果子类没重写 `run()`，调用时用父类的版本；重写了就用子类的版本（多态）**判断一个变量是否是某个类型可以用`isinstance()`判断。

```python
class Animal(object):
    def run(self):
        print('Animal is running...')
class Dog(Animal):
    def run(self):
        print('Dog is running...')

class Cat(Animal):
    def run(self):
        print('Cat is running...') 
d = Dog()
d.run()
c = Cat()
c.run()
```

2.多态：在父类下新增子类时，不必对其他子类做修改。

3.对于静态语言（例如Java）来说，如果需要传入`Animal`类型，则传入的对象必须是`Animal`类型或者它的子类，否则，将无法调用`run()`方法。对于Python这样的动态语言来说，则不一定需要传入`Animal`类型。

## （三）、为什么拆文件

让职责更清楚，看文件名就知道去哪找代码，不会在一个大文件里来回翻；避免文件太长；可以在不同的文件同时工作，方便多人/多任务协作；方便测试和排错；方便添加新代码。

# 十三、JSON

`json.dumps(obj)`把Python对象变成 JSON **字符串**，`json.loads(s)`把JSON的字符串反序列化。`dump(obj,f)`方法可以直接把JSON写入一个`file-like Object`，`load(f)`方法从`file-like Object`中读取字符串并反序列化。末尾的 **s** 表示 **string（字符串）**。

| JSON类型     | Python类型   |
| ---------- | ---------- |
| {}         | dict       |
| []         | list       |
| "string"   | str        |
| 1234.56    | int或float  |
| true/false | True/False |
| null       | None       |

# 十四、requests

1.**HTTP 请求长什么样**

HTTP 请求就是一段固定格式的文本：  **请求行 + 请求头 + 空行 + 请求体（可选）**。GET 的参数通常写在网址 `?` 后面，没有请求体；
POST 的数据通常放在请求体里；`requests` 的作用就是帮你把 Python 参数自动拼成这种格式，再通过网络发给服务器。

`requests.get('https://httpbin.org/get', params={'key1': 'value1'})`

请求文本例子：

```
GET /get?key1=value1 HTTP/1.1
Host: httpbin.org
User-Agent: python-requests/2.34.2
Accept: */*
Accept-Encoding: gzip, deflate
Connection: keep-alive

```

┌─────────────────────────────┐
│ ① 请求行                    │
├─────────────────────────────┤
│ ② 请求头（多行 Key: Value） │
├─────────────────────────────┤
│ ③ 空行                      │
├─────────────────────────────┤
│ ④ 请求体（可选）            │
└─────────────────────────────┘

2.**requests 超时**

**超时**防止服务器卡死，程序一直傻等：`r = requests.get(url, timeout=5)`，其中 `timeout=5` 指最多等 5 秒，超过 5 秒服务器还没给完整响应，就抛超时异常。`timeout` 不是“总共一定 5 秒”，它有两段：连接超时和读取超时。只写 `timeout=5` 时，requests 会把这两段都按 5 秒处理。可以写`r = requests.get(url, timeout=(3, 10))`，意思是：连接最多等 3 秒，读取最多等 10 秒。

| 异常                                   | 含义             |
| ------------------------------------ | -------------- |
| `requests.exceptions.ConnectTimeout` | 连接阶段超时         |
| `requests.exceptions.ReadTimeout`    | 读取阶段超时         |
| `requests.exceptions.Timeout`        | 上面两者的父类，捕获它更通用 |

3.**状态码处理**

| 状态码       | 含义       | 比喻     |
| --------- | -------- | ------ |
| `200`     | 成功       | 办好了    |
| `201`     | 创建成功     | 新业务办好了 |
| `301/302` | 重定向      | 去另一个窗口 |
| `400`     | 请求有问题    | 你表格填错了 |
| `401`     | 未认证      | 你没带证件  |
| `403`     | 禁止访问     | 你没权限   |
| `404`     | 找不到      | 没这个业务  |
| `429`     | 请求太多     | 你来得太频繁 |
| `500`     | 服务器内部错误  | 客服系统坏了 |
| `502/503` | 网关/服务不可用 | 系统暂时挂了 |

有两种处理状态码的方式：

| 写法                         | 作用                          | 适合场景               |
|:--------------------------:|:---------------------------:|:------------------:|
| `if r.status_code == 200:` | 自己判断怎么处理                    | 你想针对不同状态码做不同处理     |
| `r.raise_for_status()`     | `r.raise_for_status()` 自动报警 | 你只想“不是成功就报错”，代码更简洁 |


