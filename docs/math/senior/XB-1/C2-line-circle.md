# 第二章 直线和圆的方程

本页面整理直线的倾斜角与斜率、直线方程的五种形式、两条直线的位置关系、圆的方程，以及直线与圆、圆与圆的位置关系。解析几何的基本思想是用代数方程研究几何图形，因此要熟练掌握“设方程—联立—消元—判别式”的方法。

## 一、直线的倾斜角与斜率

### 1. 倾斜角

当直线 $l$ 与 $x$ 轴相交时，取 $x$ 轴作为基准，$x$ 轴正方向与直线 $l$ 向上的方向之间所成的角 $\alpha$ 叫作直线 $l$ 的**倾斜角**。

当直线与 $x$ 轴平行或重合时，规定其倾斜角为 $0^\circ$。因此，直线的倾斜角范围是

$$
0^\circ\leqslant\alpha<180^\circ.
$$

### 2. 斜率

直线的斜率 $k$ 定义为倾斜角 $\alpha$ 的正切：

$$
k=\tan\alpha\quad\left(\alpha\neq90^\circ\right).
$$

当 $\alpha=90^\circ$ 时，直线垂直于 $x$ 轴，斜率不存在。

若直线经过两点 $P_1(x_1,y_1)$，$P_2(x_2,y_2)$，且 $x_1\neq x_2$，则

$$
k=\frac{y_2-y_1}{x_2-x_1}.
$$

<figure class="math-figure">
<svg viewBox="0 0 420 280" width="100%" style="max-width:420px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="直线的倾斜角与斜率">
<defs>
<marker id="arrow-xb1a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="220" x2="400" y2="220" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1a)"/>
<line x1="70" y1="260" x2="70" y2="30" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1a)"/>
<text x="388" y="212" font-size="13" fill="currentColor">x</text>
<text x="78" y="42" font-size="13" fill="currentColor">y</text>
<text x="56" y="238" font-size="13" fill="currentColor">O</text>
<line x1="110" y1="200" x2="360" y2="80" stroke="#1e88e5" stroke-width="2.2"/>
<line x1="110" y1="200" x2="330" y2="200" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<line x1="330" y1="200" x2="330" y2="80" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<path d="M 150 200 A 40 40 0 0 0 146 182.7" fill="none" stroke="#e53935" stroke-width="1.7"/>
<text x="132" y="194" font-size="14" fill="#e53935">α</text>
<text x="205" y="218" font-size="13" fill="currentColor">Δx</text>
<text x="338" y="145" font-size="13" fill="currentColor">Δy</text>
<text x="268" y="112" font-size="13" fill="#1e88e5">k=tan α</text>
</svg>
<figcaption>图 1　直线的倾斜角 $\alpha$ 与斜率 $k$。斜率等于倾斜角的正切，也等于纵坐标增量与横坐标增量之比。</figcaption>
</figure>

## 二、直线方程的五种形式

| 名称 | 方程 | 适用条件 |
|:----:|:-----|:---------|
| 点斜式 | $y-y_0=k(x-x_0)$ | 已知直线上一点 $(x_0,y_0)$ 和斜率 $k$ |
| 斜截式 | $y=kx+b$ | 已知斜率 $k$ 和在 $y$ 轴上的截距 $b$ |
| 两点式 | $\dfrac{y-y_1}{y_2-y_1}=\dfrac{x-x_1}{x_2-x_1}$ | 已知两点，且 $x_1\neq x_2$，$y_1\neq y_2$ |
| 截距式 | $\dfrac{x}{a}+\dfrac{y}{b}=1$ | 已知在 $x$ 轴、$y$ 轴上的截距，且 $a,b\neq0$ |
| 一般式 | $Ax+By+C=0$ | $A,B$ 不同时为零 |

一般式是直线方程的统一形式，其他形式都可以化为一般式。使用点斜式、斜截式时，要注意斜率不存在的情况；使用截距式时，要注意截距为零的情况。

!!! warning "截距不是距离"
    截距是直线与坐标轴交点的坐标，可以为正、为负，也可以为零；距离一定是非负数。

## 三、两条直线的位置关系

### 1. 平行与垂直

设两条直线的斜率都存在，分别为 $k_1,k_2$，则

$$
l_1\parallel l_2\iff k_1=k_2\quad\text{且截距不同},
$$

$$
l_1\perp l_2\iff k_1k_2=-1.
$$

若两条直线的一般式方程分别为

$$
l_1:A_1x+B_1y+C_1=0,\qquad l_2:A_2x+B_2y+C_2=0,
$$

则

$$
l_1\parallel l_2\iff A_1B_2-A_2B_1=0\quad\text{且}\quad A_1C_2-A_2C_1\neq0,
$$

$$
l_1\perp l_2\iff A_1A_2+B_1B_2=0.
$$

### 2. 交点

两条直线的交点坐标就是它们方程组成的方程组的解。若方程组有唯一解，则两直线相交；若无解，则两直线平行；若有无穷多解，则两直线重合。

### 3. 距离公式

点 $P(x_0,y_0)$ 到直线 $Ax+By+C=0$ 的距离为

$$
d=\frac{\lvert Ax_0+By_0+C\rvert}{\sqrt{A^2+B^2}}.
$$

两条平行直线 $Ax+By+C_1=0$ 与 $Ax+By+C_2=0$ 之间的距离为

$$
d=\frac{\lvert C_1-C_2\rvert}{\sqrt{A^2+B^2}}.
$$

## 四、圆的方程

### 1. 标准方程

以点 $C(a,b)$ 为圆心、$r$ 为半径的圆的标准方程为

$$
(x-a)^2+(y-b)^2=r^2.
$$

### 2. 一般方程

圆的一般方程为

$$
x^2+y^2+Dx+Ey+F=0.
$$

配方得

$$
\left(x+\frac{D}{2}\right)^2+\left(y+\frac{E}{2}\right)^2=\frac{D^2+E^2-4F}{4}.
$$

当 $D^2+E^2-4F>0$ 时，方程表示圆，圆心为

$$
\left(-\frac{D}{2},-\frac{E}{2}\right),
$$

半径为

$$
r=\frac{1}{2}\sqrt{D^2+E^2-4F}.
$$

当 $D^2+E^2-4F=0$ 时，方程表示一个点；当 $D^2+E^2-4F<0$ 时，方程不表示任何图形。

<figure class="math-figure">
<svg viewBox="0 0 420 300" width="100%" style="max-width:420px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="圆与直线相交的弦">
<line x1="60" y1="190" x2="360" y2="190" stroke="#1e88e5" stroke-width="1.8"/>
<circle cx="210" cy="150" r="90" fill="none" stroke="currentColor" stroke-width="1.8"/>
<line x1="210" y1="150" x2="210" y2="190" stroke="#e53935" stroke-width="1.8" stroke-dasharray="4 4"/>
<line x1="210" y1="150" x2="129.4" y2="190" stroke="#2e7d32" stroke-width="1.8"/>
<circle cx="210" cy="150" r="3.5" fill="currentColor"/>
<circle cx="129.4" cy="190" r="3.5" fill="#1e88e5"/>
<circle cx="290.6" cy="190" r="3.5" fill="#1e88e5"/>
<path d="M 210 178 L 198 178 L 198 190" fill="none" stroke="currentColor" stroke-width="1.1"/>
<text x="216" y="145" font-size="13" fill="currentColor">C</text>
<text x="216" y="176" font-size="13" fill="#e53935">d</text>
<text x="156" y="184" font-size="13" fill="#1e88e5">A</text>
<text x="296" y="184" font-size="13" fill="#1e88e5">B</text>
<text x="158" y="166" font-size="13" fill="#2e7d32">r</text>
<text x="90" y="270" font-size="13" fill="currentColor">弦长 |AB|=2√(r²-d²)</text>
</svg>
<figcaption>图 2　直线与圆相交。圆心到直线的距离 $d$、半径 $r$ 与半弦长构成直角三角形。</figcaption>
</figure>

## 五、直线与圆、圆与圆的位置关系

### 1. 直线与圆的位置关系

设圆心到直线的距离为 $d$，圆的半径为 $r$，则

| 关系 | 条件 | 公共点个数 |
|:----:|:-----|:----------:|
| 相交 | $d<r$ | $2$ |
| 相切 | $d=r$ | $1$ |
| 相离 | $d>r$ | $0$ |

当直线与圆相交时，弦长为

$$
\lvert AB\rvert=2\sqrt{r^2-d^2}.
$$

当直线与圆相切时，圆心到直线的距离等于半径，切线与过切点的半径垂直。

### 2. 圆与圆的位置关系

设两圆的圆心距为 $d$，半径分别为 $r_1,r_2$，则

| 关系 | 条件 |
|:----:|:-----|
| 外离 | $d>r_1+r_2$ |
| 外切 | $d=r_1+r_2$ |
| 相交 | $\lvert r_1-r_2\rvert<d<r_1+r_2$ |
| 内切 | $d=\lvert r_1-r_2\rvert$ |
| 内含 | $d<\lvert r_1-r_2\rvert$ |

### 3. 圆的切线

过圆外一点 $P$ 作圆的切线，切线长为

$$
\lvert PT\rvert=\sqrt{\lvert PC\rvert^2-r^2},
$$

其中 $C$ 为圆心，$T$ 为切点。

求过圆外一点的切线方程时，通常设切线斜率，利用圆心到切线的距离等于半径求解；若斜率不存在，还要单独检验垂直于 $x$ 轴的直线。

## 六、典型例题

???+ example "例 1　求平行直线方程"
    求过点 $P(2,1)$ 且与直线 $3x-4y+5=0$ 平行的直线方程。

    **解**：已知直线的斜率为

    $$
    k=\frac{3}{4}.
    $$

    由点斜式，所求直线方程为

    $$
    y-1=\frac{3}{4}(x-2).
    $$

    化为一般式：

    $$
    3x-4y-2=0.
    $$

???+ example "例 2　求圆心与半径"
    求圆 $x^2+y^2-4x+6y-3=0$ 的圆心和半径。

    **解**：配方得

    $$
    (x^2-4x+4)+(y^2+6y+9)=3+4+9,
    $$

    即

    $$
    (x-2)^2+(y+3)^2=16.
    $$

    所以圆心为 $(2,-3)$，半径为 $4$。

???+ example "例 3　直线与圆的位置关系"
    判断直线 $3x+4y-5=0$ 与圆 $x^2+y^2=4$ 的位置关系，并求弦长。

    **解**：圆心为 $(0,0)$，半径 $r=2$。圆心到直线的距离为

    $$
    d=\frac{\lvert 3\times0+4\times0-5\rvert}{\sqrt{3^2+4^2}}=\frac{5}{5}=1.
    $$

    因为 $d=1<2=r$，所以直线与圆相交。弦长为

    $$
    \lvert AB\rvert=2\sqrt{r^2-d^2}=2\sqrt{4-1}=2\sqrt{3}.
    $$

## 七、易错点整理

- **斜率不存在**：垂直于 $x$ 轴的直线没有斜率，设直线方程时要单独讨论。
- **截距为零**：使用截距式时，要排除直线过原点的情况。
- **平行条件**：用一般式判断平行时，除了 $A_1B_2-A_2B_1=0$，还要排除两直线重合。
- **距离公式**：点到直线的距离公式中，直线必须化为一般式，且 $A,B$ 不同时为零。
- **切线漏解**：过圆外一点求切线时，若设斜率，容易漏掉斜率不存在的切线。
