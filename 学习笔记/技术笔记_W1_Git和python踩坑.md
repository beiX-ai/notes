# 技术笔记 W1：Git 和 Python 踩坑

> 记录时间：2026-12-14
> 环境：Windows 11 ｜ Python 3.12.10（`D:\Python312`）｜ Git 2.56.1 ｜ PySide6 6.12.1
> 内容：W1 学习 Git / Python 过程中实际踩过的坑、问过的问题、做过的练习

---

## 一、Git

### 1. 仓库与远程

| 仓库              | 本地路径                       | GitHub                    |
| --------------- | -------------------------- | ------------------------- |
| python-learning | `E:\Learn\python-learning` | `beiX-ai/python-learning` |
| notes           | `E:\Learn\notes`           | `beiX-ai/notes`           |

- 两个仓库默认分支都是 **`main`**，不是 `master`。输 `git checkout master` 会报 `pathspec 'master' did not match any file(s)`）。
- origin 用的是 SSH 地址：`ssh://git@ssh.github.com:443/beiX-ai/notes.git`（走 443 端口，原因见下面第 2 条）。
- SSH 公钥已添加到 GitHub（标题“Windows PC”，`SHA256:u/EiMxpQf1WRxC1kEbEdamkTqDYnPnLReegiSOzE1b1U`）。
- 第一次 push 成功之后，提交历史：`4e3f07b` → `26327b2` → `5f0b1e2` → `caa2254` → `0b15367`。

### 1.5 坑：HTTPS 连 GitHub 报 CRYPT_E_NO_REVOCATION_CHECK

- **现象**：`git clone` 报 `fatal: unable to access 'https://github.com/...': schannel: next InitializeSecurityContext failed: CRYPT_E_NO_REVOCATION_CHECK (0x80092012)`。
- **原因**：网络环境（Steam++ / Watt Toolkit 改写 hosts + 访问 127.0.0.1 反代）+ schannel 的证书吊销检查失败。
- **排查经过**（这三步都是坑）：
  - 只设 `git config --global http.schannelCheckRevoke false` → 仍失败；
  - 改 `http.sslBackend openssl` → `error adding trust anchors from file: C:/Users/Admin（无密码）/AppData/Local/Programs/Git/ucrt64/etc/ssl/certs/ca-bundle.crt`（路径含中文用户名和全角括号，openssl 读不到）；
  - 把证书复制到 `E:\Learn\certs\ca-bundle.crt` → 又报 `unable to get local issuer certificate (20)`；
  - 最终：`git config --global http.sslBackend schannel` + `http.schannelCheckRevoke false` → clone/push 正常（这也是为什么现在全局配置里有这两行）。
- **教训**：报错先看错误码（`CRYPT_E_NO_REVOCATION_CHECK` = 证书吊销检查失败）；全局配置改过要记下来；本机加速器会改 hosts，排查网络问题先看 hosts 和代理。

### 2. 坑：SSH 连不上 GitHub（22 端口 Connection refused）

- **现象**：`ssh -T git@github.com` 报 `Connection refused`。

- **排查**：

  - 看 hosts：`type C:\Windows\System32\drivers\etc\hosts`，里面有一段 `# Steam++ Start`，把 `github.com`、`api.github.com`、`raw.githubusercontent.com` 等都指向了 `127.0.0.1`；
  - 看端口：`Get-NetTCPConnection -LocalPort 443` 发现是 Steam++ 的 Accelerator（PID 14128）在监听。

- **原因**：Steam++（Watt Toolkit）为了加速改写了 hosts，把 GitHub 域名指到本机，但本机 22 端口没人监听，所以 SSH 默认的 22 端口连不上。

- **解决**：改走 GitHub 的备用 SSH 端口 443：

  ```powershell
  git remote set-url origin ssh://git@ssh.github.com:443/beiX-ai/notes.git
  ```

  或者写进 `~/.ssh/config`（效果一样，更通用）：

  ```
  Host github.com
      HostName ssh.github.com
      Port 443
      User git
  ```

- **注意**：没有去删 hosts 里的 Steam++ 段——Steam++ 还开着时会再写回去；换 443 端口最省事。以后不用 Steam++ 时，可以在它的设置里还原 hosts。

### 3. 坑：中文用户名导致 SSH 路径乱码

- **现象**：`git push` 报 `Could not create directory '/c/Users/Admin\243\250.../.ssh'`（用户名里带中文和全角括号被搞成乱码）。

- **原因**：Git 自带的 ssh 处理这种路径出错。

- **解决**：让 Git 改用 Windows 系统自带的 OpenSSH：

  ```powershell
  git config --global core.sshCommand C:/Windows/System32/OpenSSH/ssh.exe
  ```

- 改完之后 `git push` 成功，SSH 走的是 `C:/Windows/System32/OpenSSH/ssh.exe`。

### 4. 分支

- 建分支 / 切换：

  ```powershell
  git branch dev          # 建分支
  git checkout dev        # 切换（老写法）
  git switch -c dev       # 建并切换（新写法，更推荐）
  ```

- **误删分支怎么找回**：

  1. `git reflog` 查看所有操作历史，找到最后一次提交（当时是 `10b0018`）；
  2. `git branch dev 10b0018` 把这个提交重新挂回 `dev` 分支。
  - 结论：删分支只是删掉“指向提交的名字”，提交本身还在，用 reflog 能找回来。

- 删除分支：`git branch -d dev`（已合并才能删，未合并要 `-D` 强删）。

### 5. stash（暂存现场）

- 用途：手头改了一半、临时要切分支处理别的事，先把未提交的修改存起来。

- 常用命令：

  ```powershell
  git stash          # 保存现场，输出 Saved working directory and index state WIP on dev: ...
  git stash list     # 查看存了哪些现场
  git stash pop      # 恢复最近一个现场，并删掉这条记录
  git stash apply    # 恢复但保留记录
  ```

- **我踩的坑**：`git stash list` 是空的。原因是——**还没执行过 `git stash`**，没存过现场，list 当然是空的，不是报错。

- 完整顺序：改文件（不 commit）→ `git stash` → `git stash list` 看到 `stash@{0}` → `git stash pop` 恢复。

- 注意：`git stash` 默认只管**已跟踪**文件的修改；新建的、没 `add` 过的文件要加 `-u`（`git stash -u`）才会一起存。

### 6. 概念问答记录

| 问题                                                | 答案                                                                                                         |
| ------------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| `cat` 是什么                                         | Linux 里查看文件内容的命令；Windows PowerShell 里 `cat` 是 `Get-Content` 的别名，效果一样                                       |
| `git checkout -- file` 和 `git restore file`       | 都是丢弃工作区修改；Git 2.23 之后把“恢复文件”拆到了 `git restore`，`checkout` 还兼管切分支，容易混。**恢复文件用 restore，切分支用 switch/checkout** |
| 文件已经删了，还要 `git rm` 吗                              | 不用，`git add 文件名` 就能登记删除（`git rm` 是“删文件 + 登记”一步完成）                                                          |
| 删了分支，提交会不会丢                                       | 不会。分支只是名字，提交还在；误删可用 reflog 找回                                                                              |
| `Your branch is ahead of origin/main by 1 commit` | 本地比远程多 1 个提交 → 还没 `git push`；push 成功后这行消失                                                                  |
| `git commit` 之后 GitHub 上怎么没变化                     | commit 只存本地仓库，要 `git push` 才上传到远程                                                                          |
| 仓库默认分支是 main，没有 master                            | 新建仓库时 GitHub 默认分支就是 main，教程里老的 master 不一定适用                                                                |

### 7. 更多坑（这一周顺手问过的）

- **`1 file changed, 2 insertions(+), 1 deletion(-)` 是什么意思**：按**行**统计——改了 1 个文件，**加了 2 行**，**删了 1 行**；不是"改了 2 个文件"。改一行 = 删 1 行 + 加 1 行；给 `.gitignore` 末尾补一个换行就是 `1 insertion 1 deletion`。想看具体改了哪几行：`git diff HEAD~1`、`git show --stat`。
- **中文显示乱码**：`.gitignore` 在 PowerShell 里显示成 `# 鎿嶄綔绯荤粺鐢熸垚`——文件本身是好的 UTF-8，是 `Get-Content` 默认按 GBK 读导致的**显示问题**，不是文件坏了。用 `Get-Content -Encoding UTF8` 或在 VS Code 里打开就正常。
- **`warning: in the working copy of 'xxx', LF will be replaced by CRLF`**：Windows 上 Git 把 LF 换行转成 CRLF 的提示，是警告不是错误；只有文本文件才有，PNG 等二进制不会出。
- **`git add -A` 出了 3 条警告 ≠ 只加了 3 个文件**：实际以 `git status` 的 `Changes to be committed` 为准（当时实际 4 个，png 不会警告）。

---

## 二、Python

### 1. 环境（已装好，位置记住）

| 项      | 值                                                      |
| ------ | ------------------------------------------------------ |
| Python | 3.12.10，`D:\Python312\python.exe`（PATH 已配，直接 `python`） |
| pip    | 25.0.1，`D:\Python312\Scripts\pip.exe`                  |
| pip 镜像 | 清华源 `https://pypi.tuna.tsinghua.edu.cn/simple`（已配置）    |
| 第三方库   | PySide6 6.12.1（做背单词软件时装的）                              |
| 编辑器/工具 | VS Code 1.149.0（已装）+ Git Bash + PowerShell             |

- **坑**：不要用 `python3` 命令——它指向 `...\WindowsApps\python3.exe`（微软商店占位符），可能弹商店。统一用 `python`。
- **坑**：PowerShell 里的 `curl` 不是真正的 curl，而是 `Invoke-WebRequest` 的别名；查版本要写 `curl.exe --version`。

### 2. 写第一个程序：hello.py

1. 用**文本编辑器**（记事本、VS Code）写代码——**不能用 Word**（会加格式）。

2. 输入：

   ```python
   print('hello, world')
   ```

   - 引号、括号必须是**英文**半角；
   - `print` 前面**不能有空格**——Python 靠缩进区分代码块，行首多空格会报 `IndentationError`。

3. 保存到 `C:\work\hello.py`：

   - 保存类型选“**所有文件**”，否则记事本会存成 `hello.py.txt`；
   - 编码选 **UTF-8**；
   - 文件名只能用英文字母、数字、下划线，必须以 `.py` 结尾。

4. 打开命令行：`Win + R` → `cmd` → 回车。

5. 切到文件所在目录：

   ```powershell
   cd C:\work
   ```

6. 运行：

   ```powershell
   python hello.py
   ```

   输出 `hello, world`。

   - 不切目录也行：`python C:\work\hello.py`；
   - 双击 `hello.py` 窗口会闪一下——是跑完就关了，不是报错。

### 3. 常见报错对照

| 报错/现象                                 | 原因                          | 解决                           |
| ------------------------------------- | --------------------------- | ---------------------------- |
| `'python' 不是内部或外部命令`                  | PATH 没配                     | 本机已配好，一般不会遇到                 |
| `can't open file 'hello.py'`          | 目录不对，或文件名其实是 `hello.py.txt` | `cd` 到正确目录；资源管理器里勾选“显示扩展名”检查 |
| `SyntaxError: invalid syntax`         | 引号/括号用了中文                   | 换成英文 `' '` `( )`             |
| `IndentationError: unexpected indent` | `print` 前面有空格               | 删掉行首空格，顶格写                   |
| 中文乱码                                  | 文件编码不是 UTF-8                | 另存为时选 UTF-8                  |

### 4. 练习：成绩提升百分比

题目：去年 72 分、今年 85 分，计算提升百分比，按 `xx.x%` 格式输出、保留 1 位小数。

**最终写法：**

```python
s1 = 72
s2 = 85
diff = s2 - s1
rate = diff / s1 * 100
print(f"{rate:.1f}%")
```

输出：`18.1%`

**我犯的错：** 写了 `print(f'\'{r:.1f}%\'')`，输出成 `'18.1%'`，**多了一对单引号**。题目里的 `'xx.x%'` 只是示意格式，引号本身不输出。

**改进点：**

1. 运算符两边加空格（PEP 8 风格）：`r = (s2 - s1) / s1 * 100`；
2. 外层用双引号 `f"{rate:.1f}%"`，就不用转义单引号；
3. 变量名 `r` 改成 `rate`，一看就懂；可以拆成 `diff`、`rate` 两步更清楚。

**知识点与坑：**

- 格式化三种写法（结果一样）：

  ```python
  print(f"{rate:.1f}%")          # f-string（推荐）
  print("%.1f%%" % rate)        # % 格式化：%% 打印一个 %
  print("{:.1f}%".format(rate)) # format 方法
  ```

- **坑**：别用 `{rate:.1%}`——`%` 格式符会**自动乘 100 再加 %**，已经乘过 100 的 `rate` 会变成 `1805.6%`。

- 词义：严格说 85 − 72 = **13 个百分点**；本题要的是“提升百分之几”，所以用 `(85-72)/72*100 ≈ 18.1%`，和教程答案一致。

### 5. 练习：温度转换（01_temperature.py）的踩坑

题目：输入 `25C` 或 `77F`，输出换算结果；输错（如 `abc`）给格式提示，不能崩。

**第一次的代码（语法错）**：

```python
if s[-1]=C
elif s[-1]=F
else print('格式不对，请写 25C 或 77F')
```

- **报错**：`SyntaxError: cannot assign to subscript here. Maybe you meant '==' instead of '='?`
- **四个错误**：① 比较用 `==`，一个等号是赋值；② `C` / `F` 要加引号 `'C'` / `'F'`（不加会被当成变量名）；③ `if` / `elif` / `else` 行尾要有冒号 `:`；④ `else` 不能直接跟语句，要换行缩进。
- **第二个坑**：输入 `abc` → 程序崩，报 `ValueError: could not convert string to float: 'AB'`。原因：`abc` 以 `C` 结尾，被当成摄氏温度进了分支，然后 `float('AB')` 转不了。
- **解决**：把判断 + 转换包进 `try/except ValueError:`，出错就输出格式提示。
- **教训**：程序只检查了"结尾字母"，没检查"前面是不是数字"——输入校验要想到各种非法输入。
- **编辑器**：f-string 里 `f` 和 `:.1f` 显示红/彩色是**语法高亮，不是错误**（真正的错误一般是红色波浪线 + 悬停有提示）；多行缩进：**选中那几行 → 按 `Tab`**（`Shift+Tab` 反向），不用一行行敲空格。
- **遗留**：空输入 `s=""` 时 `s[-1]` 会 `IndexError`（还没处理，后面学异常处理再补）。

### 6. 类型转换的坑（笔记 `python-learning.md` 已记）

- `int('2.5')` → `ValueError`；要 `int(float('2.5'))`。`int(2.5)` = 2（截断，不是四舍五入）。
- `bool('0')` = `True`（非空字符串都是真）；`bool(0)` = `False`。
- 浮点误差：`0.1 + 0.2` = `0.30000000000000004`；`2.675` 保留两位 → `2.67`（"五成双" + 二进制近似）。

---

## 三、命令速查

```powershell
# Git
git status                         # 看工作区/暂存区状态
git add 文件名 / git add .          # 加入暂存区
git commit -m "说明"                # 提交到本地仓库
git push                           # 推送到 GitHub
git log --oneline                  # 看提交历史
git diff                           # 看工作区改了什么（没 add 的）
git diff HEAD~1                    # 看这次提交改了什么
git show --stat                    # 看某次提交的文件统计
git reflog                         # 看操作历史（找回误删分支/提交）
git stash / git stash list / git stash pop
git checkout 分支名  /  git switch 分支名

# Python
python --version                   # 看版本
python hello.py                    # 运行文件
python                              # 进入交互式解释器（>>>）
```

---

## 四、一句话总结

**Git**：改文件 → `git add` → `git commit` → `git push`；分支丢了用 `reflog` 找回；SSH 走 443 端口、指定系统 OpenSSH；`stash list` 空是因为没 `stash` 过。
**Python**：英文符号 + 顶格写 + 保存为 `.py` + UTF-8；用 `f"{x:.1f}%"` 格式化，别多打引号，也别用 `.1%`（会再乘 100）。
