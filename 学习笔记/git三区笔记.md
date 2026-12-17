# Git 三区笔记

工作区是电脑上能看到、能编辑的那个项目文件夹，是实际改文件的地方。

暂存区是文件 `git add` 之后、`commit` 之前所在的位置，在文件上传到仓库之前，必须在暂存区经过。

仓库是本地版本库，用来保存历史版本，使用 `git push` 可以推送到远程仓库。

==`git add` 不是把文件“搬”进暂存区——文件一直待在工作区，暂存区存的是**这次准备提交的版本快照**。`git commit` 把暂存区内容存成一个历史版本到本地仓库，`git push` 再上传到远程。==

**一句话流程：改文件 → `git add` → `git commit` → `git push`**

## 流程图

![Git 三区流程图](../图片/git三区流程图.svg)

## Mermaid 版本（可直接改文字）

```mermaid
flowchart LR
    WD["工作区<br/>改文件的地方"]
    ST["暂存区<br/>git add 之后"]
    LR["本地仓库<br/>git commit 之后"]
    RR["远程仓库<br/>git push 之后"]

    WD -->|git add| ST
    ST -->|git commit| LR
    LR -->|git push| RR
```

> 图片版在 `../图片/git三区流程图.svg`，用浏览器直接打开就能看；Mermaid 版在 GitHub、Typora 等支持 Mermaid 的地方会自动渲染成图。
