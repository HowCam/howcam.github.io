# 第六章 平面向量及其应用

本页面整理平面向量的概念、线性运算、数量积、坐标表示，以及正弦定理、余弦定理和解三角形的基本方法。向量既有大小又有方向，是连接代数与几何的重要工具。

## 一、向量的概念

### 1. 向量与有向线段

既有大小又有方向的量叫作**向量**。向量可以用有向线段表示，有向线段的长度表示向量的大小，箭头所指的方向表示向量的方向。

以 $A$ 为起点、$B$ 为终点的向量记作 $\overrightarrow{AB}$，也可以用粗体小写字母 $\boldsymbol{a},\boldsymbol{b},\boldsymbol{c}$ 表示。

向量 $\boldsymbol{a}$ 的大小叫作向量的**模**，记作 $\lvert\boldsymbol{a}\rvert$。

### 2. 几种特殊的向量

| 名称 | 定义 |
|:-----|:-----|
| 零向量 | 长度为 $0$ 的向量，记作 $\boldsymbol{0}$，方向任意 |
| 单位向量 | 长度为 $1$ 的向量 |
| 相等向量 | 长度相等且方向相同的向量 |
| 相反向量 | 长度相等且方向相反的向量 |
| 平行向量 | 方向相同或相反的向量，也叫共线向量 |
| 垂直向量 | 夹角为 $90^\circ$ 的向量 |

规定零向量与任意向量平行。相等向量可以平移到同一起点，因此向量是“自由向量”。

!!! warning "向量平行与直线平行"
    向量平行只要求方向相同或相反，不要求所在直线重合。因此“向量 $\boldsymbol{a}\parallel\boldsymbol{b}$”与“直线 $a\parallel b$”的含义不同。

## 二、向量的线性运算

### 1. 向量加法

**三角形法则**：将向量 $\boldsymbol{b}$ 的起点移到向量 $\boldsymbol{a}$ 的终点，则以 $\boldsymbol{a}$ 的起点为起点、以 $\boldsymbol{b}$ 的终点为终点的向量就是 $\boldsymbol{a}+\boldsymbol{b}$。

**平行四边形法则**：以同一点为起点作向量 $\boldsymbol{a},\boldsymbol{b}$，以这两个向量为邻边作平行四边形，则从共同起点出发的对角线所表示的向量就是 $\boldsymbol{a}+\boldsymbol{b}$。

<figure class="math-figure">
<svg viewBox="0 0 420 300" width="100%" style="max-width:420px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="向量加法的平行四边形法则">
<defs>
<marker id="arrow-c6a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="70" y1="250" x2="210" y2="197.5" stroke="#1e88e5" stroke-width="2.2" marker-end="url(#arrow-c6a)"/>
<line x1="70" y1="250" x2="140" y2="110" stroke="#e53935" stroke-width="2.2" marker-end="url(#arrow-c6a)"/>
<line x1="70" y1="250" x2="280" y2="57.5" stroke="#2e7d32" stroke-width="2.6" marker-end="url(#arrow-c6a)"/>
<line x1="210" y1="197.5" x2="280" y2="57.5" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="140" y1="110" x2="280" y2="57.5" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<circle cx="70" cy="250" r="3.5" fill="currentColor"/>
<text x="54" y="268" font-size="14" fill="currentColor">O</text>
<text x="132" y="212" font-size="15" fill="#1e88e5">a</text>
<text x="96" y="170" font-size="15" fill="#e53935">b</text>
<text x="180" y="142" font-size="15" fill="#2e7d32">a+b</text>
<text x="112" y="40" font-size="14" fill="currentColor">平行四边形法则</text>
</svg>
<figcaption>图 1　向量加法的平行四边形法则。以 $\boldsymbol{a},\boldsymbol{b}$ 为邻边作平行四边形，对角线表示 $\boldsymbol{a}+\boldsymbol{b}$。</figcaption>
</figure>

向量加法满足交换律和结合律：

$$
\boldsymbol{a}+\boldsymbol{b}=\boldsymbol{b}+\boldsymbol{a},\qquad
(\boldsymbol{a}+\boldsymbol{b})+\boldsymbol{c}=\boldsymbol{a}+(\boldsymbol{b}+\boldsymbol{c}).
$$

### 2. 向量减法

向量减法定义为加上相反向量：

$$
\boldsymbol{a}-\boldsymbol{b}=\boldsymbol{a}+(-\boldsymbol{b}).
$$

若 $\overrightarrow{OA}=\boldsymbol{a}$，$\overrightarrow{OB}=\boldsymbol{b}$，则

$$
\overrightarrow{BA}=\boldsymbol{a}-\boldsymbol{b}.
$$

也就是说，从同一点出发的两个向量之差，方向由减向量的终点指向被减向量的终点。

### 3. 数乘运算

实数 $\lambda$ 与向量 $\boldsymbol{a}$ 的乘积 $\lambda\boldsymbol{a}$ 仍然是一个向量，其长度为

$$
\lvert\lambda\boldsymbol{a}\rvert=\lvert\lambda\rvert\lvert\boldsymbol{a}\rvert.
$$

当 $\lambda>0$ 时，$\lambda\boldsymbol{a}$ 与 $\boldsymbol{a}$ 方向相同；当 $\lambda<0$ 时，方向相反；当 $\lambda=0$ 时，$\lambda\boldsymbol{a}=\boldsymbol{0}$。

数乘满足

$$
\lambda(\mu\boldsymbol{a})=(\lambda\mu)\boldsymbol{a},\qquad
(\lambda+\mu)\boldsymbol{a}=\lambda\boldsymbol{a}+\mu\boldsymbol{a},\qquad
\lambda(\boldsymbol{a}+\boldsymbol{b})=\lambda\boldsymbol{a}+\lambda\boldsymbol{b}.
$$

### 4. 共线向量定理

向量 $\boldsymbol{b}$ 与非零向量 $\boldsymbol{a}$ 共线的充要条件是存在唯一实数 $\lambda$，使得

$$
\boldsymbol{b}=\lambda\boldsymbol{a}.
$$

由此可得：$A,B,C$ 三点共线的充要条件是存在实数 $\lambda,\mu$，使得

$$
\overrightarrow{OC}=\lambda\overrightarrow{OA}+\mu\overrightarrow{OB},\qquad \lambda+\mu=1.
$$

## 三、向量的数量积

### 1. 数量积的定义

已知两个非零向量 $\boldsymbol{a},\boldsymbol{b}$，它们的夹角为 $\theta$，则数量

$$
\boldsymbol{a}\cdot\boldsymbol{b}=\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert\cos\theta
$$

叫作 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的**数量积**（或内积）。

规定零向量与任意向量的数量积为 $0$。

<figure class="math-figure">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="向量数量积与投影">
<defs>
<marker id="arrow-c6b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="60" y1="240" x2="370" y2="240" stroke="#1e88e5" stroke-width="2.2" marker-end="url(#arrow-c6b)"/>
<line x1="60" y1="240" x2="250" y2="100" stroke="#e53935" stroke-width="2.2" marker-end="url(#arrow-c6b)"/>
<line x1="250" y1="100" x2="250" y2="240" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<line x1="60" y1="240" x2="250" y2="240" stroke="#2e7d32" stroke-width="5" opacity="0.65"/>
<path d="M 110 240 A 50 50 0 0 0 100.2 210.3" fill="none" stroke="#e53935" stroke-width="1.8"/>
<text x="112" y="224" font-size="14" fill="#e53935">θ</text>
<text x="145" y="258" font-size="14" fill="#1e88e5">a</text>
<text x="150" y="150" font-size="14" fill="#e53935">b</text>
<text x="132" y="222" font-size="13" fill="#2e7d32">b 在 a 上的投影</text>
<text x="70" y="40" font-size="14" fill="currentColor">a·b=|a||b|cosθ</text>
<path d="M 250 228 L 238 228 L 238 240" fill="none" stroke="currentColor" stroke-width="1.2"/>
</svg>
<figcaption>图 2　数量积的几何意义。$\boldsymbol{a}\cdot\boldsymbol{b}$ 等于 $\lvert\boldsymbol{a}\rvert$ 与 $\boldsymbol{b}$ 在 $\boldsymbol{a}$ 方向上投影长度的乘积。</figcaption>
</figure>

### 2. 数量积的性质

- $\boldsymbol{a}\cdot\boldsymbol{a}=\lvert\boldsymbol{a}\rvert^2$，即 $\lvert\boldsymbol{a}\rvert=\sqrt{\boldsymbol{a}\cdot\boldsymbol{a}}$；
- $\boldsymbol{a}\perp\boldsymbol{b}\iff \boldsymbol{a}\cdot\boldsymbol{b}=0$；
- $\cos\theta=\dfrac{\boldsymbol{a}\cdot\boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert}$；
- 数量积满足交换律：$\boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{b}\cdot\boldsymbol{a}$；
- 数量积对加法满足分配律：$\boldsymbol{a}\cdot(\boldsymbol{b}+\boldsymbol{c})=\boldsymbol{a}\cdot\boldsymbol{b}+\boldsymbol{a}\cdot\boldsymbol{c}$；
- 数量积不满足结合律，即 $(\boldsymbol{a}\cdot\boldsymbol{b})\boldsymbol{c}$ 一般不等于 $\boldsymbol{a}(\boldsymbol{b}\cdot\boldsymbol{c})$。

!!! warning "数量积的结果是数"
    数量积 $\boldsymbol{a}\cdot\boldsymbol{b}$ 的结果是一个实数，不是向量。因此不能写成 $\boldsymbol{a}\cdot\boldsymbol{b}=\boldsymbol{c}$ 这样的向量等式。

## 四、向量的坐标表示

### 1. 坐标运算

在平面直角坐标系中，设

$$
\boldsymbol{a}=(x_1,y_1),\qquad \boldsymbol{b}=(x_2,y_2),
$$

则

$$
\boldsymbol{a}+\boldsymbol{b}=(x_1+x_2,\ y_1+y_2),
$$

$$
\boldsymbol{a}-\boldsymbol{b}=(x_1-x_2,\ y_1-y_2),
$$

$$
\lambda\boldsymbol{a}=(\lambda x_1,\ \lambda y_1),
$$

$$
\boldsymbol{a}\cdot\boldsymbol{b}=x_1x_2+y_1y_2.
$$

向量 $\boldsymbol{a}$ 的模为

$$
\lvert\boldsymbol{a}\rvert=\sqrt{x_1^2+y_1^2}.
$$

### 2. 平行与垂直的坐标条件

设 $\boldsymbol{a}=(x_1,y_1)$，$\boldsymbol{b}=(x_2,y_2)$，且 $\boldsymbol{a},\boldsymbol{b}$ 均非零，则

$$
\boldsymbol{a}\parallel\boldsymbol{b}\iff x_1y_2-x_2y_1=0,
$$

$$
\boldsymbol{a}\perp\boldsymbol{b}\iff x_1x_2+y_1y_2=0.
$$

### 3. 夹角与距离

两向量夹角的余弦为

$$
\cos\theta=\frac{x_1x_2+y_1y_2}{\sqrt{x_1^2+y_1^2}\sqrt{x_2^2+y_2^2}}.
$$

若 $A(x_1,y_1)$，$B(x_2,y_2)$，则

$$
\lvert AB\rvert=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}.
$$

## 五、正弦定理与余弦定理

### 1. 正弦定理

在 $\triangle ABC$ 中，角 $A,B,C$ 所对的边分别为 $a,b,c$，外接圆半径为 $R$，则

$$
\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}=2R.
$$

正弦定理常用于已知两角与一边，或已知两边与其中一边的对角解三角形。

### 2. 余弦定理

$$
a^2=b^2+c^2-2bc\cos A,
$$

$$
b^2=a^2+c^2-2ac\cos B,
$$

$$
c^2=a^2+b^2-2ab\cos C.
$$

余弦定理的变形为

$$
\cos A=\frac{b^2+c^2-a^2}{2bc}.
$$

余弦定理常用于已知三边，或已知两边及其夹角解三角形。

### 3. 三角形面积

$$
S_{\triangle ABC}=\frac{1}{2}ab\sin C=\frac{1}{2}bc\sin A=\frac{1}{2}ac\sin B.
$$

### 4. 解三角形的常见类型

| 已知条件 | 使用定理 | 注意 |
|:---------|:---------|:-----|
| 两角与一边 | 正弦定理 | 先由内角和求第三角 |
| 两边与夹角 | 余弦定理 | 先求第三边 |
| 三边 | 余弦定理 | 先求角，注意三角形不等式 |
| 两边与其中一边的对角 | 正弦定理或余弦定理 | 可能有两解、一解或无解 |

## 六、典型例题

???+ example "例 1　向量的坐标运算"
    已知 $\boldsymbol{a}=(1,2)$，$\boldsymbol{b}=(3,-1)$，求 $\boldsymbol{a}+\boldsymbol{b}$，$2\boldsymbol{a}-\boldsymbol{b}$，$\boldsymbol{a}\cdot\boldsymbol{b}$，$\lvert\boldsymbol{a}\rvert$，以及 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 夹角的余弦值。

    **解**：

    $$
    \boldsymbol{a}+\boldsymbol{b}=(1+3,\ 2-1)=(4,1),
    $$

    $$
    2\boldsymbol{a}-\boldsymbol{b}=(2,4)-(3,-1)=(-1,5),
    $$

    $$
    \boldsymbol{a}\cdot\boldsymbol{b}=1\times3+2\times(-1)=1.
    $$

    又

    $$
    \lvert\boldsymbol{a}\rvert=\sqrt{1^2+2^2}=\sqrt{5},\qquad
    \lvert\boldsymbol{b}\rvert=\sqrt{3^2+(-1)^2}=\sqrt{10}.
    $$

    所以

    $$
    \cos\theta=\frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert}
    =\frac{1}{\sqrt{5}\sqrt{10}}=\frac{\sqrt{2}}{10}.
    $$

???+ example "例 2　余弦定理解三角形"
    在 $\triangle ABC$ 中，$a=3$，$b=4$，$C=60^\circ$，求边 $c$。

    **解**：由余弦定理，

    $$
    c^2=a^2+b^2-2ab\cos C=9+16-2\times3\times4\times\frac{1}{2}=13.
    $$

    所以 $c=\sqrt{13}$。

???+ example "例 3　数量积求夹角"
    已知 $\lvert\boldsymbol{a}\rvert=2$，$\lvert\boldsymbol{b}\rvert=3$，$\boldsymbol{a}\cdot\boldsymbol{b}=3$，求 $\boldsymbol{a}$ 与 $\boldsymbol{b}$ 的夹角。

    **解**：

    $$
    \cos\theta=\frac{\boldsymbol{a}\cdot\boldsymbol{b}}{\lvert\boldsymbol{a}\rvert\lvert\boldsymbol{b}\rvert}
    =\frac{3}{2\times3}=\frac{1}{2}.
    $$

    因为 $0^\circ\leqslant\theta\leqslant180^\circ$，所以 $\theta=60^\circ$。

???+ example "例 4　向量证明平行四边形的性质"
    证明：平行四边形的两条对角线互相平分。

    **证明**：以点 $A$ 为原点，设

    $$
    \overrightarrow{AB}=\boldsymbol{b},\qquad \overrightarrow{AD}=\boldsymbol{d}.
    $$

    因为 $ABCD$ 是平行四边形，所以

    $$
    \overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}=\boldsymbol{b}+\boldsymbol{d},
    $$

    从而点 $C$ 的位置向量为 $\boldsymbol{b}+\boldsymbol{d}$。又点 $B,D$ 的位置向量分别为 $\boldsymbol{b},\boldsymbol{d}$，所以

    对角线 $AC$ 的中点的位置向量为

    $$
    \frac{\boldsymbol{0}+(\boldsymbol{b}+\boldsymbol{d})}{2}=\frac{\boldsymbol{b}+\boldsymbol{d}}{2},
    $$

    对角线 $BD$ 的中点的位置向量为

    $$
    \frac{\boldsymbol{b}+\boldsymbol{d}}{2}.
    $$

    两条对角线的中点重合，因此平行四边形的两条对角线互相平分。

## 七、易错点整理

- **零向量**：零向量方向任意，与任意向量平行，但不能说零向量与某向量垂直。
- **数量积符号**：$\boldsymbol{a}\cdot\boldsymbol{b}>0$ 只说明夹角为锐角或零角，不能说明两向量同向。
- **平行与垂直**：坐标条件下，平行看“交叉相乘相等”，垂直看“对应相乘相加为零”。
- **解三角形多解**：已知两边与其中一边的对角时，要注意可能出现两解，需结合三角形内角和与边角关系检验。
- **向量夹角**：向量夹角的范围是 $[0^\circ,180^\circ]$，不是 $[0^\circ,360^\circ)$。
