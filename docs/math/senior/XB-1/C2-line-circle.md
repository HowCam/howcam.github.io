# 第二章 直线和圆的方程

本页面整理直线的倾斜角与斜率、直线方程的五种形式、两条直线的位置关系、含参直线过定点、对称问题与到角公式，以及圆的方程和直线与圆、圆与圆的位置关系。解析几何的基本思想是用代数方程研究几何图形，因此要熟练掌握“设方程—联立—消元—判别式”的方法。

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

### 4. 到角公式与夹角公式

两条直线 $l_1,l_2$ 相交时，把直线 $l_1$ 绕交点按逆时针方向旋转到与 $l_2$ 重合所转的角 $\theta$，叫作 **$l_1$ 到 $l_2$ 的角**，简称**到角**。到角有方向，取值范围为

$$
0<\theta<\pi.
$$

设 $l_1,l_2$ 的斜率分别为 $k_1,k_2$，且 $1+k_1k_2\neq0$，则

$$
\tan\theta=\frac{k_2-k_1}{1+k_1k_2}.
$$

当 $1+k_1k_2=0$ 时，两直线垂直，到角为 $90^\circ$。

两条直线所成的**夹角** $\varphi$ 不考虑方向，取值范围为

$$
0\leqslant\varphi\leqslant\frac{\pi}{2}.
$$

夹角公式为

$$
\tan\varphi=\left|\frac{k_2-k_1}{1+k_1k_2}\right|.
$$

!!! note "到角与夹角的区别"
    到角描述“从哪条直线转到哪条直线”，有方向；夹角只描述两条直线张开的大小，没有方向。由 $\tan\theta$ 的符号可以判断到角是锐角还是钝角：$\tan\theta>0$ 时为锐角，$\tan\theta<0$ 时为钝角。

!!! warning "斜率不存在时"
    到角公式要求两条直线的斜率都存在。若其中一条直线垂直于 $x$ 轴，应结合倾斜角或方向向量判断，不能直接代入斜率公式。

<!-- 图 2 -->
<figure class="math-figure">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="两条相交直线的到角与夹角">
<line x1="60" y1="190" x2="400" y2="190" stroke="#1e88e5" stroke-width="2"/>
<line x1="170" y1="86" x2="290" y2="294" stroke="#e53935" stroke-width="2"/>
<circle cx="230" cy="190" r="3" fill="currentColor"/>
<path d="M 300 190 A 70 70 0 0 0 195 129.4" fill="none" stroke="#2e7d32" stroke-width="1.8"/>
<path d="M 160 190 A 70 70 0 0 1 195 129.4" fill="none" stroke="currentColor" stroke-width="1.8"/>
<text x="392" y="182" font-size="14" fill="#1e88e5">l₁</text>
<text x="158" y="78" font-size="14" fill="#e53935">l₂</text>
<text x="238" y="208" font-size="14" fill="currentColor">O</text>
<text x="276" y="106" font-size="14" fill="#2e7d32">θ</text>
<text x="138" y="140" font-size="14" fill="currentColor">φ</text>
</svg>
<figcaption>图 2　直线 $l_1$ 到 $l_2$ 的角 $\theta$ 与两直线的夹角 $\varphi$。到角有方向，夹角取锐角或直角。</figcaption>
</figure>

## 四、含参直线过定点

含有一个或多个参数的直线方程，随着参数变化，直线通常也在变化。有些直线系无论参数取何值，都经过同一个定点，这类问题叫作**含参直线过定点**问题。

### 1. 参数分离法

把直线方程按参数整理，写成

$$
m(A_1x+B_1y+C_1)+(A_2x+B_2y+C_2)=0
$$

的形式。若点 $P(x,y)$ 对任意 $m$ 都满足该方程，则必须有

$$
\begin{cases}
A_1x+B_1y+C_1=0,\\
A_2x+B_2y+C_2=0.
\end{cases}
$$

方程组的解就是直线系所经过的定点。

若两条基准直线平行，则方程组无解或有无穷多解，此时直线系通常不过定点，而是一组平行直线。

### 2. 特殊值法

取两个便于计算的参数值，得到两条具体的直线，求出它们的交点，再把交点代回原方程检验。这种方法适合选择题、填空题，但解答题中仍建议用参数分离法说明“对任意参数都成立”。

!!! warning "不要漏掉参数退化情形"
    分离参数后，要注意参数取值是否会使 $x,y$ 的系数同时为零。若系数同时为零，方程可能不再表示直线，需要单独讨论。

<!-- 图 3 -->
<figure class="math-figure">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="含参直线系经过定点">
<defs>
<marker id="arrow-xb1e" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="220" x2="430" y2="220" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1e)"/>
<line x1="170" y1="280" x2="170" y2="30" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1e)"/>
<text x="418" y="212" font-size="13" fill="currentColor">x</text>
<text x="178" y="42" font-size="13" fill="currentColor">y</text>
<text x="156" y="238" font-size="13" fill="currentColor">O</text>
<line x1="170" y1="100" x2="330" y2="260" stroke="#1e88e5" stroke-width="1.7" opacity="0.85"/>
<line x1="170" y1="180" x2="410" y2="180" stroke="#e53935" stroke-width="1.7" opacity="0.85"/>
<line x1="170" y1="260" x2="370" y2="60" stroke="#2e7d32" stroke-width="1.7" opacity="0.85"/>
<line x1="210" y1="260" x2="330" y2="20" stroke="currentColor" stroke-width="1.5" stroke-dasharray="5 4" opacity="0.55"/>
<circle cx="250" cy="180" r="4" fill="currentColor"/>
<text x="262" y="206" font-size="13" fill="currentColor">P</text>
</svg>
<figcaption>图 3　含参直线系中的每一条直线都经过定点 $P(2,1)$。</figcaption>
</figure>

## 五、对称问题

解析几何中的对称问题，核心是“垂直”和“中点”两个条件。点关于点、点关于直线、直线关于点、直线关于直线的对称，都可以转化为求对称点。

### 1. 点关于点对称

设点 $P(x_0,y_0)$ 关于点 $M(a,b)$ 的对称点为 $P'(x',y')$。因为 $M$ 是线段 $PP'$ 的中点，所以

$$
\frac{x_0+x'}{2}=a,\qquad \frac{y_0+y'}{2}=b,
$$

即

$$
P'(2a-x_0,\ 2b-y_0).
$$

### 2. 点关于直线对称

设点 $P(x_0,y_0)$ 关于直线 $l:Ax+By+C=0$ 的对称点为 $P'(x',y')$，则满足两个条件：

1. 线段 $PP'$ 的中点在直线 $l$ 上；
2. 直线 $PP'$ 与 $l$ 垂直，即 $PP'$ 的方向与 $l$ 的法向量 $(A,B)$ 平行。

由此可得

$$
x'=x_0-\frac{2A(Ax_0+By_0+C)}{A^2+B^2},
$$

$$
y'=y_0-\frac{2B(Ax_0+By_0+C)}{A^2+B^2}.
$$

实际解题时不必死记公式，按“中点 + 垂直”列方程组更稳妥。

!!! tip "特殊对称轴"
    若对称轴是 $x=a$，则 $P'(2a-x_0,y_0)$；若对称轴是 $y=b$，则 $P'(x_0,2b-y_0)$。

### 3. 直线关于点对称

设直线 $l:Ax+By+C=0$ 关于点 $M(a,b)$ 的对称直线为 $l'$。对 $l'$ 上任意一点 $X(x,y)$，它关于 $M$ 的对称点 $X'(2a-x,2b-y)$ 在 $l$ 上，所以

$$
A(2a-x)+B(2b-y)+C=0,
$$

整理得

$$
Ax+By-(2Aa+2Bb+C)=0.
$$

因此 $l'$ 与 $l$ 平行；若 $M$ 在 $l$ 上，则 $l'$ 与 $l$ 重合。

### 4. 直线关于直线对称

求直线 $l$ 关于直线 $m$ 的对称直线 $l'$，通常分两步：

1. 若 $l$ 与 $m$ 相交，先求出交点 $P$；
2. 在 $l$ 上任取一点 $Q$（通常取坐标简单的点），求出 $Q$ 关于 $m$ 的对称点 $Q'$，则直线 $PQ'$ 就是 $l'$。

特殊情形：

- 若 $l\parallel m$，则 $l'\parallel l$。可设 $l'$ 的方程为与 $l$ 同法向量的平行线，再利用 $m$ 到 $l$ 与 $m$ 到 $l'$ 的距离相等求截距。
- 若 $l\perp m$ 或 $l$ 与 $m$ 重合，则 $l'=l$。

!!! note "通法总结"
    对称问题一般先找“关键点”：已知点、交点或任取的一点；再根据“垂直”和“中点”求对称点；最后用对称点确定直线。

<!-- 图 4 -->
<figure class="math-figure">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="点关于直线对称">
<line x1="60" y1="20" x2="340" y2="300" stroke="currentColor" stroke-width="2"/>
<line x1="250" y1="110" x2="150" y2="210" stroke="currentColor" stroke-width="1.3" stroke-dasharray="5 4"/>
<circle cx="250" cy="110" r="4" fill="#e53935"/>
<circle cx="150" cy="210" r="4" fill="#1e88e5"/>
<circle cx="200" cy="160" r="3.5" fill="currentColor"/>
<path d="M 207 167 L 200 174 L 193 167" fill="none" stroke="currentColor" stroke-width="1.2"/>
<line x1="221.5" y1="131.5" x2="228.5" y2="138.5" stroke="currentColor" stroke-width="1.4"/>
<line x1="171.5" y1="181.5" x2="178.5" y2="188.5" stroke="currentColor" stroke-width="1.4"/>
<text x="348" y="288" font-size="14" fill="currentColor">l</text>
<text x="258" y="104" font-size="13" fill="#e53935">P</text>
<text x="134" y="224" font-size="13" fill="#1e88e5">P′</text>
<text x="178" y="164" font-size="13" fill="currentColor">H</text>
</svg>
<figcaption>图 4　点 $P$ 关于直线 $l$ 的对称点为 $P'$，直线 $l$ 垂直平分线段 $PP'$。</figcaption>
</figure>

## 六、圆的方程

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
<text x="108" y="206" font-size="13" fill="#1e88e5">A</text>
<text x="296" y="184" font-size="13" fill="#1e88e5">B</text>
<text x="158" y="166" font-size="13" fill="#2e7d32">r</text>
<text x="90" y="270" font-size="13" fill="currentColor">弦长 |AB|=2√(r²-d²)</text>
</svg>
<figcaption>图 5　直线与圆相交。圆心到直线的距离 $d$、半径 $r$ 与半弦长构成直角三角形。</figcaption>
</figure>

## 七、直线与圆、圆与圆的位置关系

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

## 八、典型例题

### 1. 直线方程与位置关系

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

???+ example "例 2　含参直线过定点"
    求证：不论 $m$ 取何值，直线

    $$
    (m+2)x+(m-1)y-3m-3=0
    $$

    恒过一个定点，并求出该定点。

    **证明**：将方程按 $m$ 整理：

    $$
    m(x+y-3)+(2x-y-3)=0.
    $$

    要使上式对任意 $m$ 都成立，只需

    $$
    \begin{cases}
    x+y-3=0,\\
    2x-y-3=0.
    \end{cases}
    $$

    解得 $x=2$，$y=1$。所以直线恒过定点 $(2,1)$。

???+ example "例 3　到角与夹角"
    已知直线 $l_1:y=1$，$l_2:y=-\sqrt3x+2$，求 $l_1$ 到 $l_2$ 的角 $\theta$ 和两直线的夹角 $\varphi$。

    **解**：两直线的斜率分别为

    $$
    k_1=0,\qquad k_2=-\sqrt3.
    $$

    由到角公式，

    $$
    \tan\theta=\frac{-\sqrt3-0}{1+0\cdot(-\sqrt3)}=-\sqrt3.
    $$

    因为 $0<\theta<\pi$，且 $\tan\theta<0$，所以

    $$
    \theta=120^\circ.
    $$

    两直线的夹角为

    $$
    \varphi=180^\circ-120^\circ=60^\circ.
    $$

    也可由夹角公式直接得到 $\tan\varphi=\sqrt3$，故 $\varphi=60^\circ$。

### 2. 对称问题

???+ example "例 4　点关于点对称"
    求点 $P(1,2)$ 关于点 $M(3,-1)$ 的对称点 $P'$。

    **解**：设 $P'(x',y')$。因为 $M$ 是 $PP'$ 的中点，所以

    $$
    \frac{1+x'}{2}=3,\qquad \frac{2+y'}{2}=-1.
    $$

    解得 $x'=5$，$y'=-4$。所以 $P'(5,-4)$。

???+ example "例 5　点关于直线对称"
    求点 $P(1,2)$ 关于直线 $l:x+y-1=0$ 的对称点 $P'$。

    **解**：设 $P'(x',y')$。直线 $l$ 的斜率为 $-1$，所以 $PP'$ 的斜率为 $1$。由 $PP'\perp l$ 且 $PP'$ 的中点在 $l$ 上，得

    $$
    \begin{cases}
    \dfrac{y'-2}{x'-1}=1,\\[6pt]
    \dfrac{x'+1}{2}+\dfrac{y'+2}{2}-1=0.
    \end{cases}
    $$

    化简得

    $$
    \begin{cases}
    y'=x'+1,\\
    x'+y'+1=0.
    \end{cases}
    $$

    解得 $x'=-1$，$y'=0$。所以 $P'(-1,0)$。

???+ example "例 6　直线关于点对称"
    求直线 $l:2x-y+1=0$ 关于点 $M(1,1)$ 的对称直线 $l'$ 的方程。

    **解**：设 $l'$ 上任意一点为 $X(x,y)$，它关于 $M(1,1)$ 的对称点为

    $$
    X'(2-x,\ 2-y).
    $$

    因为 $X'$ 在 $l$ 上，所以

    $$
    2(2-x)-(2-y)+1=0.
    $$

    化简得

    $$
    2x-y-3=0.
    $$

    所以 $l'$ 的方程为 $2x-y-3=0$。

???+ example "例 7　直线关于直线对称"
    求直线 $l:y=2x$ 关于直线 $m:y=x$ 对称的直线 $l'$ 的方程。

    **解**：直线 $l$ 与 $m$ 交于原点 $O(0,0)$。

    在 $l$ 上取一点 $Q(1,2)$。点 $Q$ 关于直线 $y=x$ 的对称点为 $Q'(2,1)$。

    因此 $l'$ 经过 $O(0,0)$ 与 $Q'(2,1)$，其斜率为

    $$
    k=\frac{1-0}{2-0}=\frac{1}{2}.
    $$

    所以

    $$
    l':y=\frac{1}{2}x.
    $$

### 3. 圆

???+ example "例 8　求圆心与半径"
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

???+ example "例 9　直线与圆的位置关系"
    判断直线 $3x+4y-5=0$ 与圆 $x^2+y^2=4$ 的位置关系，并求弦长。

    **解**：圆心为 $(0,0)$，半径 $r=2$。圆心到直线的距离为

    $$
    d=\frac{\lvert 3\times0+4\times0-5\rvert}{\sqrt{3^2+4^2}}=\frac{5}{5}=1.
    $$

    因为 $d=1<2=r$，所以直线与圆相交。弦长为

    $$
    \lvert AB\rvert=2\sqrt{r^2-d^2}=2\sqrt{4-1}=2\sqrt{3}.
    $$

## 九、易错点整理

- **斜率不存在**：垂直于 $x$ 轴的直线没有斜率，设直线方程时要单独讨论。
- **截距为零**：使用截距式时，要排除直线过原点的情况。
- **平行条件**：用一般式判断平行时，除了 $A_1B_2-A_2B_1=0$，还要排除两直线重合。
- **距离公式**：点到直线的距离公式中，直线必须化为一般式，且 $A,B$ 不同时为零。
- **含参直线**：分离参数后要检验两条基准直线是否平行；参数使 $x,y$ 的系数同时为零时，要单独讨论方程是否仍表示直线。
- **对称条件**：点关于直线对称必须同时满足“中点在对称轴上”和“连线与对称轴垂直”，只用一个条件会漏解。
- **线关于线对称**：不要忘记讨论两直线平行、垂直或重合的情况；平行时不能通过求交点来解。
- **到角与夹角**：到角有方向，夹角无方向；分母 $1+k_1k_2=0$ 时是 $90^\circ$，不能直接代入公式。
- **切线漏解**：过圆外一点求切线时，若设斜率，容易漏掉斜率不存在的切线。
