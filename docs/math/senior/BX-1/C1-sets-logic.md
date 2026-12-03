# 第一章 集合与常用逻辑用语

本页面梳理集合的概念与表示、集合间的基本关系与运算，以及充分条件、必要条件和全称量词、存在量词。集合语言是高中数学的“基础语法”，后续的函数定义域、方程与不等式的解集、概率中的样本空间，都要用集合来表述。

## 一、集合的概念与表示

### 1. 集合与元素

**集合**：把一些确定的、彼此不同的对象作为一个整体来研究，这个整体叫作集合，通常用大写字母 $A,B,C,\cdots$ 表示。

**元素**：集合中的每一个对象叫作这个集合的元素，通常用小写字母 $a,b,c,\cdots$ 表示。

若 $a$ 是集合 $A$ 的元素，记作 $a\in A$；若 $a$ 不是集合 $A$ 的元素，记作 $a\notin A$。

集合中的元素具有三个基本特征。

| 特征 | 含义 | 作用 |
|:----:|:-----|:-----|
| 确定性 | 任一对象是否属于该集合是确定的 | 排除“高个子”“接近 $1$ 的数”这类模糊对象 |
| 互异性 | 同一集合中不能重复出现相同元素 | 写集合时要合并重复元素 |
| 无序性 | 元素排列顺序不影响集合本身 | $\{1,2\}=\{2,1\}$ |

### 2. 常用数集

| 记号 | 名称 | 说明 |
|:----:|:-----|:-----|
| $\mathbf{N}$ | 自然数集 | 包含 $0$ |
| $\mathbf{N}^{*}$ 或 $\mathbf{N}_{+}$ | 正整数集 | 不包含 $0$ |
| $\mathbf{Z}$ | 整数集 | 正整数、$0$、负整数 |
| $\mathbf{Q}$ | 有理数集 | 可表示为两个整数之比的数 |
| $\mathbf{R}$ | 实数集 | 数轴上所有点对应的数 |
| $\mathbf{C}$ | 复数集 | 形如 $a+b\mathrm{i}$ 的数 |

### 3. 集合的表示法

**列举法**：把集合中的元素一一列举出来，写在花括号内，如 $\{1,2,3\}$。

**描述法**：用集合中元素的共同特征表示集合，如 $\{x\mid x>1\}$、$\{(x,y)\mid x+y=1\}$。使用描述法时，要写清代表元素的类型，避免把“数集”与“点集”混淆。

**图示法**：用韦恩图（Venn 图）直观表示集合之间的关系与运算。

!!! warning "易错点"
    $\{x\mid y=x^2\}$ 表示函数 $y=x^2$ 的自变量取值集合，即 $\mathbf{R}$；$\{y\mid y=x^2\}$ 表示函数值的集合，即 $[0,+\infty)$；$\{(x,y)\mid y=x^2\}$ 表示抛物线上的点集。三者含义完全不同。

## 二、集合间的基本关系

### 1. 子集、真子集与相等

**子集**：若集合 $A$ 中任意一个元素都是集合 $B$ 中的元素，则称 $A$ 是 $B$ 的子集，记作 $A\subseteq B$（或 $B\supseteq A$）。

**真子集**：若 $A\subseteq B$，且存在 $b\in B$ 但 $b\notin A$，则称 $A$ 是 $B$ 的真子集，记作 $A\subsetneq B$。

**集合相等**：若 $A\subseteq B$ 且 $B\subseteq A$，则 $A=B$。证明两个集合相等，通常就是“互相包含”。

**空集**：不含任何元素的集合叫作空集，记作 $\varnothing$。规定空集是任何集合的子集，即 $\varnothing\subseteq A$；空集是任何非空集合的真子集。

### 2. 子集个数

若有限集合 $A$ 含有 $n$ 个元素，则：

- $A$ 的子集个数为 $2^n$；
- $A$ 的真子集个数为 $2^n-1$；
- $A$ 的非空子集个数为 $2^n-1$；
- $A$ 的非空真子集个数为 $2^n-2$。

!!! tip "理解方法"
    构造子集时，每个元素都有“选”与“不选”两种可能，因此共有 $2^n$ 种选择。去掉“全不选”得到非空子集，去掉“全选”得到真子集。

## 三、集合的基本运算

### 1. 交集、并集与补集

| 运算 | 定义 | 记号 |
|:----:|:-----|:----:|
| 交集 | 由既属于 $A$ 又属于 $B$ 的所有元素组成 | $A\cap B=\{x\mid x\in A\text{ 且 }x\in B\}$ |
| 并集 | 由属于 $A$ 或属于 $B$ 的所有元素组成 | $A\cup B=\{x\mid x\in A\text{ 或 }x\in B\}$ |
| 补集 | 全集 $U$ 中不属于 $A$ 的所有元素组成 | $\complement_U A=\{x\mid x\in U\text{ 且 }x\notin A\}$ |

补集依赖于全集。同一个集合在不同全集下的补集一般不同，因此涉及补集的问题必须先明确全集。

### 2. 常用运算性质

- $A\cap A=A$，$A\cup A=A$；
- $A\cap\varnothing=\varnothing$，$A\cup\varnothing=A$；
- $A\cap B\subseteq A\subseteq A\cup B$；
- $A\subseteq B\iff A\cap B=A\iff A\cup B=B$；
- 德摩根律：$\complement_U(A\cap B)=(\complement_U A)\cup(\complement_U B)$，$\complement_U(A\cup B)=(\complement_U A)\cap(\complement_U B)$；
- 分配律：$A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$，$A\cup(B\cap C)=(A\cup B)\cap(A\cup C)$。

### 3. 容斥原理

对两个有限集合，有

$$
|A\cup B|=|A|+|B|-|A\cap B|.
$$

对三个有限集合，有

$$
|A\cup B\cup C|=|A|+|B|+|C|-|A\cap B|-|B\cap C|-|C\cap A|+|A\cap B\cap C|.
$$

容斥原理的本质是“先全部加起来，再减去重复计算的部分，最后补回被多减的部分”。

### 4. 区间

设 $a<b$，常用的区间表示如下。

| 区间 | 含义 |
|:----:|:-----|
| $[a,b]$ | $\{x\mid a\leqslant x\leqslant b\}$ |
| $(a,b)$ | $\{x\mid a<x<b\}$ |
| $[a,b)$ | $\{x\mid a\leqslant x<b\}$ |
| $(a,+\infty)$ | $\{x\mid x>a\}$ |
| $(-\infty,b]$ | $\{x\mid x\leqslant b\}$ |

!!! note "端点取舍"
    区间端点是否包含，取决于不等号是否带等号。涉及定义域时，分母不为零、偶次根号下非负、对数的真数为正，都会影响端点的取舍。

## 四、充分条件与必要条件

### 1. 基本概念

设 $p,q$ 是两个命题。若“若 $p$，则 $q$”为真命题，记作 $p\Rightarrow q$。

- 若 $p\Rightarrow q$，则称 $p$ 是 $q$ 的**充分条件**，$q$ 是 $p$ 的**必要条件**；
- 若 $p\Rightarrow q$ 且 $q\Rightarrow p$，则称 $p$ 是 $q$ 的**充要条件**，记作 $p\iff q$；
- 若 $p\Rightarrow q$ 但 $q\not\Rightarrow p$，则称 $p$ 是 $q$ 的**充分不必要条件**；
- 若 $q\Rightarrow p$ 但 $p\not\Rightarrow q$，则称 $p$ 是 $q$ 的**必要不充分条件**；
- 若 $p\not\Rightarrow q$ 且 $q\not\Rightarrow p$，则称 $p$ 是 $q$ 的**既不充分也不必要条件**。

### 2. 集合观点

设

$$
A=\{x\mid p(x)\text{ 成立}\},\qquad B=\{x\mid q(x)\text{ 成立}\}.
$$

则

$$
p\Rightarrow q\iff A\subseteq B.
$$

因此：

- 若 $A\subsetneq B$，则 $p$ 是 $q$ 的充分不必要条件；
- 若 $B\subsetneq A$，则 $p$ 是 $q$ 的必要不充分条件；
- 若 $A=B$，则 $p$ 是 $q$ 的充要条件。

!!! tip "小范围推大范围"
    集合 $A$ 越小，条件 $p$ 越“强”，越容易推出 $q$。例如 $x>1$ 能推出 $x>0$，但 $x>0$ 不能推出 $x>1$，所以“$x>1$”是“$x>0$”的充分不必要条件。

## 五、全称量词与存在量词

### 1. 全称量词与全称量词命题

短语“所有的”“任意一个”在逻辑中通常叫作**全称量词**，用符号 $\forall$ 表示。含有全称量词的命题叫作**全称量词命题**，一般形式为

$$
\forall x\in M,\ p(x).
$$

### 2. 存在量词与存在量词命题

短语“存在一个”“至少有一个”在逻辑中通常叫作**存在量词**，用符号 $\exists$ 表示。含有存在量词的命题叫作**存在量词命题**，一般形式为

$$
\exists x\in M,\ p(x).
$$

### 3. 命题的否定

全称量词命题的否定是存在量词命题，存在量词命题的否定是全称量词命题。

$$
\neg\bigl(\forall x\in M,\ p(x)\bigr)\iff \exists x\in M,\ \neg p(x),
$$

$$
\neg\bigl(\exists x\in M,\ p(x)\bigr)\iff \forall x\in M,\ \neg p(x).
$$

否定时要注意“改量词、否结论”，只否定结论，不否定条件中的范围。

!!! warning "常见错误"
    命题“$\forall x\in\mathbf{R}$，$x^2+x+1>0$”的否定是“$\exists x\in\mathbf{R}$，$x^2+x+1\leqslant 0$”，而不是“$\forall x\in\mathbf{R}$，$x^2+x+1\leqslant 0$”。

## 六、典型例题

???+ example "例 1　集合的运算"
    已知全集 $U=\mathbf{R}$，$A=\{x\mid -1<x\leqslant 3\}$，$B=\{x\mid x\geqslant 2\}$，求 $A\cap B$，$A\cup B$，$\complement_U A$。

    **解**：在数轴上表示两个集合。

    $$
    A\cap B=\{x\mid 2\leqslant x\leqslant 3\}=[2,3],
    $$

    $$
    A\cup B=\{x\mid x>-1\}=(-1,+\infty),
    $$

    $$
    \complement_U A=\{x\mid x\leqslant -1\text{ 或 }x>3\}=(-\infty,-1]\cup(3,+\infty).
    $$

???+ example "例 2　含参集合与空集"
    已知集合 $A=\{x\mid ax-1=0\}$，$B=\{1,2\}$。若 $A\subseteq B$，求实数 $a$ 的值。

    **解**：先讨论 $A$ 是否为空集。

    当 $a=0$ 时，方程 $ax-1=0$ 无解，$A=\varnothing$。因为空集是任何集合的子集，所以 $A\subseteq B$ 成立。

    当 $a\neq 0$ 时，$A=\left\{\dfrac{1}{a}\right\}$。由 $A\subseteq B$ 得

    $$
    \frac{1}{a}=1\quad\text{或}\quad\frac{1}{a}=2,
    $$

    解得 $a=1$ 或 $a=\dfrac{1}{2}$。

    综上，$a$ 的值为 $0,1,\dfrac{1}{2}$。

    !!! note "反思"
        含参集合问题中，空集往往是最容易被遗漏的情况。看到“$A\subseteq B$”时，应先问：$A$ 可不可以为空集？

???+ example "例 3　充分必要条件的判断"
    判断“$x>1$”是“$x>0$”的什么条件。

    **解**：设 $A=\{x\mid x>1\}$，$B=\{x\mid x>0\}$，则 $A=(1,+\infty)$，$B=(0,+\infty)$，所以 $A\subsetneq B$。

    因此 $x>1\Rightarrow x>0$，但 $x>0\not\Rightarrow x>1$。所以“$x>1$”是“$x>0$”的充分不必要条件。

## 七、易错点整理

- **忽略空集**：讨论 $A\subseteq B$、$A\cap B=\varnothing$ 等问题时，要先考虑 $A=\varnothing$ 的情形。
- **忽视互异性**：由集合相等求参数时，求出参数后要代回检验，排除使元素重复的取值。
- **混淆数集与点集**：$\{x\mid y=x^2\}$、$\{y\mid y=x^2\}$、$\{(x,y)\mid y=x^2\}$ 表示不同的集合。
- **补集忘记全集**：求补集前先明确全集 $U$，补集是相对于 $U$ 而言的。
- **否定量词不彻底**：命题的否定要同时改变量词并否定结论。
