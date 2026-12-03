# 第三章 圆锥曲线

本页面整理椭圆、双曲线、抛物线的定义、标准方程与几何性质，以及直线与圆锥曲线位置关系的基本处理方法。圆锥曲线是解析几何的核心内容，解题时要注意“定义优先、方程联立、设而不求”三条思路。

## 一、椭圆

### 1. 定义

平面内与两个定点 $F_1,F_2$ 的距离之和等于常数 $2a$（$2a>\lvert F_1F_2\rvert$）的点的轨迹叫作**椭圆**。两个定点叫作椭圆的焦点，两焦点间的距离叫作焦距，记作 $2c$。

$$
\lvert PF_1\rvert+\lvert PF_2\rvert=2a\quad(2a>2c>0).
$$

### 2. 标准方程

焦点在 $x$ 轴上的椭圆标准方程为

$$
\frac{x^2}{a^2}+\frac{y^2}{b^2}=1\quad(a>b>0),
$$

其中

$$
b^2=a^2-c^2.
$$

焦点在 $y$ 轴上的椭圆标准方程为

$$
\frac{y^2}{a^2}+\frac{x^2}{b^2}=1\quad(a>b>0).
$$

### 3. 几何性质

以 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$（$a>b>0$）为例：

| 性质 | 内容 |
|:-----|:-----|
| 范围 | $\lvert x\rvert\leqslant a$，$\lvert y\rvert\leqslant b$ |
| 顶点 | $(\pm a,0)$，$(0,\pm b)$ |
| 焦点 | $(\pm c,0)$ |
| 长轴 | 长轴长为 $2a$，短轴长为 $2b$ |
| 离心率 | $e=\dfrac{c}{a}\in(0,1)$ |
| 对称性 | 关于 $x$ 轴、$y$ 轴和原点对称 |

离心率 $e$ 越接近 $1$，椭圆越扁平；$e$ 越接近 $0$，椭圆越接近圆。

<figure class="math-figure">
<svg viewBox="0 0 520 320" width="100%" style="max-width:520px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="椭圆的焦点与几何性质">
<defs>
<marker id="arrow-xb1b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="160" x2="500" y2="160" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1b)"/>
<line x1="260" y1="300" x2="260" y2="25" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1b)"/>
<ellipse cx="260" cy="160" rx="170" ry="110" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<line x1="130.4" y1="160" x2="369.3" y2="75.7" stroke="#e53935" stroke-width="1.7"/>
<line x1="389.6" y1="160" x2="369.3" y2="75.7" stroke="#e53935" stroke-width="1.7"/>
<circle cx="130.4" cy="160" r="3.5" fill="#e53935"/>
<circle cx="389.6" cy="160" r="3.5" fill="#e53935"/>
<circle cx="369.3" cy="75.7" r="3.5" fill="#1e88e5"/>
<circle cx="260" cy="160" r="2.5" fill="currentColor"/>
<text x="116" y="178" font-size="13" fill="#e53935">F₁</text>
<text x="394" y="178" font-size="13" fill="#e53935">F₂</text>
<text x="376" y="72" font-size="13" fill="#1e88e5">P</text>
<text x="246" y="180" font-size="13" fill="currentColor">O</text>
<text x="300" y="154" font-size="13" fill="currentColor">c</text>
<text x="338" y="166" font-size="13" fill="currentColor">a</text>
<text x="268" y="96" font-size="13" fill="currentColor">b</text>
<text x="120" y="42" font-size="14" fill="currentColor">|PF₁|+|PF₂|=2a</text>
</svg>
<figcaption>图 1　椭圆上任意一点到两个焦点的距离之和为 $2a$。其中 $b^2=a^2-c^2$。</figcaption>
</figure>

## 二、双曲线

### 1. 定义

平面内与两个定点 $F_1,F_2$ 的距离之差的绝对值等于常数 $2a$（$0<2a<\lvert F_1F_2\rvert$）的点的轨迹叫作**双曲线**。

$$
\bigl\lvert\lvert PF_1\rvert-\lvert PF_2\rvert\bigr\rvert=2a\quad(0<2a<2c).
$$

### 2. 标准方程

焦点在 $x$ 轴上的双曲线标准方程为

$$
\frac{x^2}{a^2}-\frac{y^2}{b^2}=1\quad(a>0,\ b>0),
$$

其中

$$
c^2=a^2+b^2.
$$

焦点在 $y$ 轴上的双曲线标准方程为

$$
\frac{y^2}{a^2}-\frac{x^2}{b^2}=1\quad(a>0,\ b>0).
$$

### 3. 几何性质

以 $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$ 为例：

| 性质 | 内容 |
|:-----|:-----|
| 范围 | $\lvert x\rvert\geqslant a$，$y\in\mathbf{R}$ |
| 顶点 | $(\pm a,0)$ |
| 焦点 | $(\pm c,0)$ |
| 实轴与虚轴 | 实轴长为 $2a$，虚轴长为 $2b$ |
| 渐近线 | $y=\pm\dfrac{b}{a}x$ |
| 离心率 | $e=\dfrac{c}{a}>1$ |
| 对称性 | 关于 $x$ 轴、$y$ 轴和原点对称 |

双曲线的离心率越大，开口越开阔。

<figure class="math-figure">
<svg viewBox="0 0 520 320" width="100%" style="max-width:520px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="双曲线的焦点、顶点与渐近线">
<defs>
<marker id="arrow-xb1c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="160" x2="500" y2="160" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1c)"/>
<line x1="260" y1="300" x2="260" y2="25" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1c)"/>
<line x1="60" y1="20" x2="460" y2="300" stroke="currentColor" stroke-dasharray="5 5" opacity="0.55"/>
<line x1="60" y1="300" x2="460" y2="20" stroke="currentColor" stroke-dasharray="5 5" opacity="0.55"/>
<path d="M 465.8 285.9 L 457.1 278.9 L 448.8 272.1 L 441.1 265.7 L 433.7 259.5 L 426.9 253.5 L 420.4 247.8 L 414.3 242.3 L 408.6 237.0 L 403.3 231.9 L 398.4 226.9 L 393.7 222.2 L 389.5 217.6 L 385.5 213.1 L 381.9 208.8 L 378.5 204.6 L 375.5 200.5 L 372.8 196.5 L 370.3 192.6 L 368.1 188.8 L 366.2 185.0 L 364.5 181.3 L 363.1 177.7 L 362.0 174.1 L 361.1 170.5 L 360.5 167.0 L 360.1 163.5 L 360.0 160.0 L 360.1 156.5 L 360.5 153.0 L 361.1 149.5 L 362.0 145.9 L 363.1 142.3 L 364.5 138.7 L 366.2 135.0 L 368.1 131.2 L 370.3 127.4 L 372.8 123.5 L 375.5 119.5 L 378.5 115.4 L 381.9 111.2 L 385.5 106.9 L 389.5 102.4 L 393.7 97.8 L 398.4 93.1 L 403.3 88.1 L 408.6 83.0 L 414.3 77.7 L 420.4 72.2 L 426.9 66.5 L 433.7 60.5 L 441.1 54.3 L 448.8 47.9 L 457.1 41.1" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<path d="M 54.2 285.9 L 62.9 278.9 L 71.2 272.1 L 78.9 265.7 L 86.3 259.5 L 93.1 253.5 L 99.6 247.8 L 105.7 242.3 L 111.4 237.0 L 116.7 231.9 L 121.6 226.9 L 126.3 222.2 L 130.5 217.6 L 134.5 213.1 L 138.1 208.8 L 141.5 204.6 L 144.5 200.5 L 147.2 196.5 L 149.7 192.6 L 151.9 188.8 L 153.8 185.0 L 155.5 181.3 L 156.9 177.7 L 158.0 174.1 L 158.9 170.5 L 159.5 167.0 L 159.9 163.5 L 160.0 160.0 L 159.9 156.5 L 159.5 153.0 L 158.9 149.5 L 158.0 145.9 L 156.9 142.3 L 155.5 138.7 L 153.8 135.0 L 151.9 131.2 L 149.7 127.4 L 147.2 123.5 L 144.5 119.5 L 141.5 115.4 L 138.1 111.2 L 134.5 106.9 L 130.5 102.4 L 126.3 97.8 L 121.6 93.1 L 116.7 88.1 L 111.4 83.0 L 105.7 77.7 L 99.6 72.2 L 93.1 66.5 L 86.3 60.5 L 78.9 54.3 L 71.2 47.9 L 62.9 41.1" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<circle cx="137.9" cy="160" r="3.5" fill="#e53935"/>
<circle cx="382.1" cy="160" r="3.5" fill="#e53935"/>
<circle cx="160" cy="160" r="3" fill="#1e88e5"/>
<circle cx="360" cy="160" r="3" fill="#1e88e5"/>
<text x="124" y="150" font-size="13" fill="#e53935">F₁</text>
<text x="386" y="150" font-size="13" fill="#e53935">F₂</text>
<text x="150" y="182" font-size="13" fill="#1e88e5">A₁</text>
<text x="364" y="182" font-size="13" fill="#1e88e5">A₂</text>
<text x="248" y="180" font-size="13" fill="currentColor">O</text>
<text x="300" y="300" font-size="13" fill="currentColor">y=±(b/a)x</text>
<text x="120" y="42" font-size="14" fill="currentColor">||PF₁|-|PF₂||=2a</text>
</svg>
<figcaption>图 2　双曲线的两个分支、顶点、焦点与渐近线。双曲线上的点到两焦点距离之差的绝对值为 $2a$。</figcaption>
</figure>

## 三、抛物线

### 1. 定义

平面内与一个定点 $F$ 和一条定直线 $l$（$F\notin l$）的距离相等的点的轨迹叫作**抛物线**。定点 $F$ 叫作焦点，定直线 $l$ 叫作准线。

$$
\lvert PF\rvert=d(P,l).
$$

### 2. 标准方程

| 方程 | 开口方向 | 焦点 | 准线 |
|:----:|:--------:|:----:|:----:|
| $y^2=2px$ | 向右 | $\left(\dfrac{p}{2},0\right)$ | $x=-\dfrac{p}{2}$ |
| $y^2=-2px$ | 向左 | $\left(-\dfrac{p}{2},0\right)$ | $x=\dfrac{p}{2}$ |
| $x^2=2py$ | 向上 | $\left(0,\dfrac{p}{2}\right)$ | $y=-\dfrac{p}{2}$ |
| $x^2=-2py$ | 向下 | $\left(0,-\dfrac{p}{2}\right)$ | $y=\dfrac{p}{2}$ |

其中 $p>0$。抛物线的离心率恒为 $1$。

<figure class="math-figure">
<svg viewBox="0 0 520 320" width="100%" style="max-width:520px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="抛物线的焦点与准线">
<defs>
<marker id="arrow-xb1d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="40" y1="160" x2="500" y2="160" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1d)"/>
<line x1="220" y1="300" x2="220" y2="25" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-xb1d)"/>
<line x1="180" y1="35" x2="180" y2="290" stroke="#e53935" stroke-width="1.6" stroke-dasharray="5 5"/>
<path d="M 310.0 280.0 L 305.6 277.0 L 301.2 274.0 L 297.0 271.0 L 292.9 268.0 L 288.9 265.0 L 285.0 262.0 L 281.3 259.0 L 277.6 256.0 L 274.1 253.0 L 270.6 250.0 L 267.3 247.0 L 264.1 244.0 L 261.0 241.0 L 258.0 238.0 L 255.2 235.0 L 252.4 232.0 L 249.8 229.0 L 247.2 226.0 L 244.8 223.0 L 242.5 220.0 L 240.3 217.0 L 238.2 214.0 L 236.3 211.0 L 234.4 208.0 L 232.7 205.0 L 231.0 202.0 L 229.5 199.0 L 228.1 196.0 L 226.8 193.0 L 225.6 190.0 L 224.6 187.0 L 223.6 184.0 L 222.8 181.0 L 222.0 178.0 L 221.4 175.0 L 220.9 172.0 L 220.5 169.0 L 220.2 166.0 L 220.1 163.0 L 220.0 160.0 L 220.1 157.0 L 220.2 154.0 L 220.5 151.0 L 220.9 148.0 L 221.4 145.0 L 222.0 142.0 L 222.8 139.0 L 223.6 136.0 L 224.6 133.0 L 225.6 130.0 L 226.8 127.0 L 228.1 124.0 L 229.5 121.0 L 231.0 118.0 L 232.7 115.0 L 234.4 112.0 L 236.3 109.0 L 238.2 106.0 L 240.3 103.0 L 242.5 100.0 L 244.8 97.0 L 247.2 94.0 L 249.8 91.0 L 252.4 88.0 L 255.2 85.0 L 258.0 82.0 L 261.0 79.0 L 264.1 76.0 L 267.3 73.0 L 270.6 70.0 L 274.1 67.0 L 277.6 64.0 L 281.3 61.0 L 285.0 58.0 L 288.9 55.0 L 292.9 52.0 L 297.0 49.0 L 301.2 46.0 L 305.6 43.0 L 310.0 40.0" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<circle cx="260" cy="160" r="4" fill="#e53935"/>
<circle cx="282.5" cy="60" r="4" fill="#1e88e5"/>
<line x1="260" y1="160" x2="282.5" y2="60" stroke="#e53935" stroke-width="1.7"/>
<line x1="282.5" y1="60" x2="180" y2="60" stroke="#e53935" stroke-width="1.7" stroke-dasharray="4 4"/>
<text x="266" y="154" font-size="13" fill="#e53935">F</text>
<text x="290" y="58" font-size="13" fill="#1e88e5">P</text>
<text x="184" y="30" font-size="13" fill="#e53935">l</text>
<text x="108" y="300" font-size="13" fill="currentColor">x=-p/2</text>
<text x="120" y="42" font-size="14" fill="currentColor">|PF|=d(P,l)</text>
</svg>
<figcaption>图 3　抛物线上的点到焦点的距离等于它到准线的距离。图中 $F$ 为焦点，$l$ 为准线。</figcaption>
</figure>

## 四、直线与圆锥曲线

### 1. 位置关系的判断

将直线方程代入圆锥曲线方程，消去一个变量，得到关于另一个变量的一元二次方程。设判别式为 $\Delta$，则

- $\Delta>0$：直线与圆锥曲线有两个公共点；
- $\Delta=0$：直线与圆锥曲线相切；
- $\Delta<0$：直线与圆锥曲线没有公共点。

对于双曲线和抛物线，还要注意直线与渐近线平行、直线与对称轴平行等特殊情况，此时消元后可能得到一次方程。

### 2. 弦长公式

设直线 $y=kx+m$ 与圆锥曲线交于 $A(x_1,y_1)$，$B(x_2,y_2)$，则

$$
\lvert AB\rvert=\sqrt{1+k^2}\lvert x_1-x_2\rvert.
$$

若直线方程为 $x=my+t$，则

$$
\lvert AB\rvert=\sqrt{1+m^2}\lvert y_1-y_2\rvert.
$$

### 3. 设而不求与点差法

处理中点弦问题时，常把两个交点坐标代入圆锥曲线方程，作差后利用平方差公式，直接得到弦的斜率与中点坐标的关系，这种方法叫作**点差法**。

以椭圆 $\dfrac{x^2}{a^2}+\dfrac{y^2}{b^2}=1$ 为例，设弦 $AB$ 的中点为 $M(x_0,y_0)$，则弦 $AB$ 的斜率为

$$
k_{AB}=-\frac{b^2x_0}{a^2y_0}\quad(y_0\neq0).
$$

!!! tip "解题策略"
    直线与圆锥曲线的问题，通常先联立方程，再用韦达定理表示 $x_1+x_2$、$x_1x_2$，最后结合弦长、面积、中点、垂直等条件求解。不要急于求出两个交点的具体坐标。

## 五、典型例题

???+ example "例 1　求椭圆方程"
    已知椭圆的焦点在 $x$ 轴上，$a=5$，$c=3$，求椭圆的标准方程和离心率。

    **解**：由 $b^2=a^2-c^2$，得

    $$
    b^2=25-9=16.
    $$

    所以椭圆的标准方程为

    $$
    \frac{x^2}{25}+\frac{y^2}{16}=1.
    $$

    离心率为

    $$
    e=\frac{c}{a}=\frac{3}{5}.
    $$

???+ example "例 2　双曲线的几何性质"
    求双曲线 $\dfrac{x^2}{9}-\dfrac{y^2}{16}=1$ 的焦点、渐近线和离心率。

    **解**：由 $a^2=9$，$b^2=16$，得 $a=3$，$b=4$，所以

    $$
    c=\sqrt{a^2+b^2}=\sqrt{9+16}=5.
    $$

    焦点为 $(\pm5,0)$，渐近线为

    $$
    y=\pm\frac{b}{a}x=\pm\frac{4}{3}x,
    $$

    离心率为

    $$
    e=\frac{c}{a}=\frac{5}{3}.
    $$

???+ example "例 3　抛物线的焦点与准线"
    求抛物线 $y^2=8x$ 的焦点坐标和准线方程。

    **解**：由 $2p=8$，得 $p=4$。所以焦点为

    $$
    \left(\frac{p}{2},0\right)=(2,0),
    $$

    准线方程为

    $$
    x=-\frac{p}{2}=-2.
    $$

???+ example "例 4　直线与椭圆相交的弦长"
    已知直线 $y=x+1$ 与椭圆 $\dfrac{x^2}{4}+y^2=1$ 交于 $A,B$ 两点，求弦长 $\lvert AB\rvert$。

    **解**：将 $y=x+1$ 代入椭圆方程，得

    $$
    \frac{x^2}{4}+(x+1)^2=1.
    $$

    整理得

    $$
    5x^2+8x=0,
    $$

    所以 $x_1=0$，$x_2=-\dfrac{8}{5}$。由弦长公式，

    $$
    \lvert AB\rvert=\sqrt{1+1^2}\left\lvert0-\left(-\frac{8}{5}\right)\right\rvert=\sqrt{2}\cdot\frac{8}{5}=\frac{8\sqrt{2}}{5}.
    $$

## 六、易错点整理

- **定义中的常数范围**：椭圆要求 $2a>2c$，双曲线要求 $0<2a<2c$，抛物线要求焦点不在准线上。
- **焦点位置**：椭圆与双曲线的标准方程要看分母大小或正负，先判断焦点在哪个坐标轴上。
- **关系式**：椭圆中 $b^2=a^2-c^2$，双曲线中 $c^2=a^2+b^2$，不要混淆。
- **渐近线**：双曲线 $\dfrac{x^2}{a^2}-\dfrac{y^2}{b^2}=1$ 的渐近线是 $y=\pm\dfrac{b}{a}x$，不是 $y=\pm\dfrac{a}{b}x$。
- **联立消元**：直线与双曲线、抛物线联立时，要注意二次项系数是否为零，避免漏掉特殊位置关系。
