# 一、 **int/float/str/bool 转换**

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


