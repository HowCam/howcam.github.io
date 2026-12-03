# 第三章 函数的概念与性质

本页面梳理函数的概念、表示法与图像变换，重点讨论单调性、奇偶性、幂函数和函数的零点。函数是高中数学的核心主线，后续的指数函数、对数函数、三角函数、数列与导数，都建立在函数语言之上。

## 一、函数的概念

### 1. 函数的定义

设 $A,B$ 是非空实数集，如果对于集合 $A$ 中的任意一个数 $x$，按照某种确定的对应关系 $f$，在集合 $B$ 中都有唯一确定的数 $y$ 与它对应，那么就称 $f:A\to B$ 为从集合 $A$ 到集合 $B$ 的一个函数，记作

$$
y=f(x),\qquad x\in A.
$$

其中，$x$ 叫作自变量，$x$ 的取值范围 $A$ 叫作函数的**定义域**；与 $x$ 对应的 $y$ 叫作函数值，函数值的集合

$$
\{f(x)\mid x\in A\}
$$

叫作函数的**值域**。

### 2. 函数的三要素

函数由**定义域、对应关系、值域**三个要素确定。其中定义域和对应关系一旦确定，值域也就随之确定。

判断两个函数是否相同，要看定义域和对应关系是否分别相同，而不能只看解析式是否长得相似。例如

$$
f(x)=x,\qquad g(x)=\frac{x^2}{x}
$$

的对应关系在 $x\neq0$ 时相同，但 $f$ 的定义域是 $\mathbf{R}$，$g$ 的定义域是 $\{x\mid x\neq0\}$，所以二者不是同一个函数。

### 3. 定义域的求法

求函数定义域时，要注意以下限制。

| 情形 | 限制条件 |
|:-----|:---------|
| 分式 $\dfrac{1}{g(x)}$ | $g(x)\neq0$ |
| 偶次根式 $\sqrt{g(x)}$ | $g(x)\geqslant0$ |
| 对数 $\log_a g(x)$ | $g(x)>0$，且 $a>0$，$a\neq1$ |
| 零次幂 $[g(x)]^0$ | $g(x)\neq0$ |
| 正切 $\tan x$ | $x\neq\dfrac{\pi}{2}+k\pi$，$k\in\mathbf{Z}$ |
| 实际问题 | 还要符合实际意义 |

若函数由几部分组成，定义域是各部分限制条件的**交集**。

### 4. 分段函数

在定义域的不同子区间上用不同解析式表示的函数叫作**分段函数**。分段函数是一个函数，不是几个函数。求分段函数的值时，要先判断自变量落在哪一段，再代入相应的解析式。

!!! warning "分段函数求值"
    已知 $f(x)$ 的分段解析式，求 $f(f(a))$ 时，应由内向外逐层计算，每次都要重新判断自变量所在的范围。

## 二、函数的表示法与图像

### 1. 三种表示法

| 方法 | 优点 | 局限 |
|:----:|:-----|:-----|
| 解析法 | 便于计算、推理和研究性质 | 不够直观 |
| 列表法 | 数据对应关系清楚 | 只能表示有限个对应值 |
| 图像法 | 直观展示变化趋势 | 精确度有限 |

### 2. 函数图像

函数 $y=f(x)$ 的图像是坐标平面上所有满足 $y=f(x)$ 的点 $(x,y)$ 组成的集合。作函数图像的一般步骤是：确定定义域、列表、描点、连线。

<figure class="math-figure">
<svg viewBox="0 0 520 340" width="100%" style="max-width:520px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="函数图像、定义域与值域示意图">
<defs>
<marker id="arrow-c3a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="40" y1="260" x2="500" y2="260" stroke="currentColor" stroke-width="1.2" marker-end="url(#arrow-c3a)"/>
<line x1="90" y1="320" x2="90" y2="30" stroke="currentColor" stroke-width="1.2" marker-end="url(#arrow-c3a)"/>
<text x="488" y="252" font-size="14" fill="currentColor">x</text>
<text x="98" y="42" font-size="14" fill="currentColor">y</text>
<text x="76" y="278" font-size="14" fill="currentColor">O</text>
<path d="M 140 220 C 180 150, 230 110, 290 105 C 350 100, 400 150, 440 220" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<line x1="140" y1="220" x2="140" y2="260" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="440" y1="220" x2="440" y2="260" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="140" y1="274" x2="440" y2="274" stroke="currentColor" stroke-width="1"/>
<line x1="140" y1="270" x2="140" y2="278" stroke="currentColor" stroke-width="1"/>
<line x1="440" y1="270" x2="440" y2="278" stroke="currentColor" stroke-width="1"/>
<text x="252" y="292" font-size="13" fill="currentColor">定义域 [a,b]</text>
<line x1="290" y1="105" x2="90" y2="105" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="76" y1="105" x2="84" y2="105" stroke="currentColor" stroke-width="1"/>
<line x1="76" y1="220" x2="84" y2="220" stroke="currentColor" stroke-width="1"/>
<line x1="80" y1="105" x2="80" y2="220" stroke="currentColor" stroke-width="1"/>
<text x="22" y="168" font-size="13" fill="currentColor">值域</text>
<line x1="350" y1="112" x2="350" y2="260" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="350" y1="112" x2="90" y2="112" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<circle cx="350" cy="112" r="3.5" fill="#e53935"/>
<text x="356" y="132" font-size="13" fill="currentColor">P(x₀,f(x₀))</text>
<text x="342" y="276" font-size="13" fill="currentColor">x₀</text>
<text x="98" y="108" font-size="13" fill="currentColor">f(x₀)</text>
<text x="316" y="88" font-size="14" fill="#1e88e5">y=f(x)</text>
</svg>
<figcaption>图 1　函数图像、定义域与值域。图像在 $x$ 轴上的投影是定义域，在 $y$ 轴上的投影是值域。</figcaption>
</figure>

### 3. 图像变换

设 $a>0$，$b>0$，常见变换如下。

| 变换 | 图像变化 |
|:-----|:---------|
| $y=f(x)+k$ | 图像向上（$k>0$）或向下（$k<0$）平移 $\lvert k\rvert$ 个单位 |
| $y=f(x+h)$ | 图像向左（$h>0$）或向右（$h<0$）平移 $\lvert h\rvert$ 个单位 |
| $y=-f(x)$ | 图像关于 $x$ 轴对称 |
| $y=f(-x)$ | 图像关于 $y$ 轴对称 |
| $y=\lvert f(x)\rvert$ | 把 $x$ 轴下方的部分翻折到 $x$ 轴上方 |
| $y=f(\lvert x\rvert)$ | 保留 $y$ 轴右侧部分，并把它对称到左侧 |
| $y=af(x)$ | 当 $a>1$ 时纵向伸长，当 $0<a<1$ 时纵向压缩 |
| $y=f(bx)$ | 当 $b>1$ 时横向压缩，当 $0<b<1$ 时横向伸长 |

!!! tip "平移口诀"
    “左加右减，上加下减”针对的是函数解析式中的自变量与函数值。例如 $y=f(x+2)$ 是 $y=f(x)$ 向左平移 $2$ 个单位，而不是向右。

## 三、函数的单调性

### 1. 定义

设函数 $f(x)$ 的定义域为 $I$，区间 $D\subseteq I$。

- 若对任意 $x_1,x_2\in D$，当 $x_1<x_2$ 时，都有 $f(x_1)<f(x_2)$，则称 $f(x)$ 在 $D$ 上**单调递增**；
- 若对任意 $x_1,x_2\in D$，当 $x_1<x_2$ 时，都有 $f(x_1)>f(x_2)$，则称 $f(x)$ 在 $D$ 上**单调递减**。

单调性必须相对于某个区间而言。例如 $y=x^2$ 在 $(-\infty,0]$ 上单调递减，在 $[0,+\infty)$ 上单调递增，但在整个 $\mathbf{R}$ 上不具有单调性。

<figure class="math-figure">
<svg viewBox="0 0 520 320" width="100%" style="max-width:520px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="函数单调性示意图">
<defs>
<marker id="arrow-c3b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="40" y1="260" x2="500" y2="260" stroke="currentColor" stroke-width="1.2" marker-end="url(#arrow-c3b)"/>
<line x1="70" y1="310" x2="70" y2="30" stroke="currentColor" stroke-width="1.2" marker-end="url(#arrow-c3b)"/>
<text x="488" y="252" font-size="14" fill="currentColor">x</text>
<text x="78" y="42" font-size="14" fill="currentColor">y</text>
<text x="56" y="278" font-size="14" fill="currentColor">O</text>
<path d="M 110 220 C 150 180, 190 120, 250 95 C 310 70, 370 150, 450 230" fill="none" stroke="#1e88e5" stroke-width="2.4"/>
<line x1="153" y1="173" x2="153" y2="260" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="208" y1="119" x2="208" y2="260" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="153" y1="173" x2="70" y2="173" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<line x1="208" y1="119" x2="70" y2="119" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<circle cx="153" cy="173" r="3.5" fill="#1e88e5"/>
<circle cx="208" cy="119" r="3.5" fill="#1e88e5"/>
<text x="146" y="278" font-size="13" fill="currentColor">x₁</text>
<text x="201" y="278" font-size="13" fill="currentColor">x₂</text>
<text x="76" y="177" font-size="13" fill="currentColor">f(x₁)</text>
<text x="76" y="123" font-size="13" fill="currentColor">f(x₂)</text>
<text x="132" y="66" font-size="14" fill="#2e7d32">单调递增</text>
<text x="370" y="132" font-size="14" fill="#c62828">单调递减</text>
</svg>
<figcaption>图 2　函数单调性示意。在递增区间上，自变量越大，函数值越大；在递减区间上则相反。</figcaption>
</figure>

### 2. 证明单调性的步骤

用定义证明函数在区间 $D$ 上单调，通常按以下步骤进行。

1. **取值**：任取 $x_1,x_2\in D$，且 $x_1<x_2$；
2. **作差**：计算 $f(x_1)-f(x_2)$；
3. **变形**：因式分解、通分、配方或有理化；
4. **定号**：判断差的符号；
5. **结论**：根据符号说明单调性。

### 3. 常用结论

- 一次函数 $y=kx+b$：$k>0$ 时在 $\mathbf{R}$ 上递增，$k<0$ 时递减；
- 反比例函数 $y=\dfrac{k}{x}$：$k>0$ 时在 $(-\infty,0)$ 和 $(0,+\infty)$ 上分别递减，$k<0$ 时分别递增；
- 二次函数 $y=ax^2+bx+c$：以对称轴为分界，两侧单调性相反；
- 在公共区间上，增函数与增函数的和为增函数，减函数与减函数的和为减函数；
- 复合函数 $y=f(g(x))$ 的单调性遵循“同增异减”：内外层单调性相同则复合函数递增，相反则递减。

## 四、函数的奇偶性

### 1. 定义

设函数 $f(x)$ 的定义域 $D$ 关于原点对称。

- 若对任意 $x\in D$，都有 $f(-x)=f(x)$，则称 $f(x)$ 为**偶函数**；
- 若对任意 $x\in D$，都有 $f(-x)=-f(x)$，则称 $f(x)$ 为**奇函数**。

定义域关于原点对称是讨论奇偶性的前提。例如 $f(x)=x^2$（$x\in[0,1]$）既不是奇函数也不是偶函数，因为定义域不关于原点对称。

<figure class="math-figure">
<svg viewBox="0 0 560 300" width="100%" style="max-width:560px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="偶函数与奇函数图像">
<defs>
<marker id="arrow-c3c" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="50" y1="230" x2="235" y2="230" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c3c)"/>
<line x1="140" y1="270" x2="140" y2="45" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c3c)"/>
<text x="225" y="223" font-size="13" fill="currentColor">x</text>
<text x="147" y="55" font-size="13" fill="currentColor">y</text>
<text x="126" y="246" font-size="13" fill="currentColor">O</text>
<path d="M 70 130 L 75 143 L 80 156 L 85 168 L 90 179 L 95 189 L 100 198 L 105 205 L 110 212 L 115 217 L 120 222 L 125 226 L 130 228 L 135 230 L 140 230 L 145 230 L 150 228 L 155 226 L 160 222 L 165 217 L 170 212 L 175 205 L 180 198 L 185 189 L 190 179 L 195 168 L 200 156 L 205 143 L 210 130" fill="none" stroke="#1e88e5" stroke-width="2.2"/>
<line x1="175" y1="205" x2="105" y2="205" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<circle cx="175" cy="205" r="3.2" fill="#e53935"/>
<circle cx="105" cy="205" r="3.2" fill="#e53935"/>
<text x="94" y="70" font-size="14" fill="currentColor">偶函数</text>
<text x="80" y="88" font-size="12" fill="currentColor">关于 y 轴对称</text>
<text x="172" y="120" font-size="13" fill="#1e88e5">y=x²</text>
<line x1="330" y1="230" x2="515" y2="230" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c3c)"/>
<line x1="420" y1="285" x2="420" y2="45" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c3c)"/>
<text x="505" y="223" font-size="13" fill="currentColor">x</text>
<text x="427" y="55" font-size="13" fill="currentColor">y</text>
<text x="406" y="246" font-size="13" fill="currentColor">O</text>
<path d="M 367.5 297.5 L 371.0 284.9 L 374.5 273.9 L 378.0 264.6 L 381.5 256.6 L 385.0 250.0 L 388.5 244.6 L 392.0 240.2 L 395.5 236.9 L 399.0 234.3 L 402.5 232.5 L 406.0 231.3 L 409.5 230.5 L 413.0 230.2 L 416.5 230.0 L 420.0 230.0 L 423.5 230.0 L 427.0 229.8 L 430.5 229.5 L 434.0 228.7 L 437.5 227.5 L 441.0 225.7 L 444.5 223.1 L 448.0 219.8 L 451.5 215.4 L 455.0 210.0 L 458.5 203.4 L 462.0 195.4 L 465.5 186.1 L 469.0 175.1" fill="none" stroke="#e53935" stroke-width="2.2"/>
<line x1="462" y1="195" x2="378" y2="265" stroke="currentColor" stroke-dasharray="4 4" opacity="0.55"/>
<circle cx="462" cy="195" r="3.2" fill="#e53935"/>
<circle cx="378" cy="265" r="3.2" fill="#e53935"/>
<text x="374" y="70" font-size="14" fill="currentColor">奇函数</text>
<text x="360" y="88" font-size="12" fill="currentColor">关于原点对称</text>
<text x="432" y="130" font-size="13" fill="#e53935">y=x³</text>
</svg>
<figcaption>图 3　偶函数与奇函数的图像特征。偶函数图像关于 $y$ 轴对称，奇函数图像关于原点对称。</figcaption>
</figure>

### 2. 奇偶性的常用结论

- 偶函数的图像关于 $y$ 轴对称，奇函数的图像关于原点对称；
- 若奇函数在 $x=0$ 处有定义，则 $f(0)=0$；
- 两个偶函数的和、差、积、商（分母不为零）仍为偶函数；
- 两个奇函数的和、差仍为奇函数，积、商为偶函数；
- 一个奇函数与一个偶函数的积、商为奇函数。

!!! warning "先看定义域"
    判断奇偶性时，第一步是检查定义域是否关于原点对称。若定义域不对称，函数一定不具有奇偶性，无需再计算 $f(-x)$。

## 五、幂函数

形如

$$
y=x^\alpha\quad(\alpha\in\mathbf{R})
$$

的函数叫作幂函数。高中阶段重点研究以下五个幂函数。

| 函数 | 定义域 | 值域 | 奇偶性 | 单调性 |
|:----:|:------:|:----:|:------:|:-------|
| $y=x$ | $\mathbf{R}$ | $\mathbf{R}$ | 奇函数 | 在 $\mathbf{R}$ 上递增 |
| $y=x^2$ | $\mathbf{R}$ | $[0,+\infty)$ | 偶函数 | 在 $(-\infty,0]$ 上递减，在 $[0,+\infty)$ 上递增 |
| $y=x^3$ | $\mathbf{R}$ | $\mathbf{R}$ | 奇函数 | 在 $\mathbf{R}$ 上递增 |
| $y=x^{\frac{1}{2}}$ | $[0,+\infty)$ | $[0,+\infty)$ | 非奇非偶 | 在 $[0,+\infty)$ 上递增 |
| $y=x^{-1}$ | $\{x\mid x\neq0\}$ | $\{y\mid y\neq0\}$ | 奇函数 | 在 $(-\infty,0)$ 和 $(0,+\infty)$ 上分别递减 |

幂函数 $y=x^\alpha$ 的图像都经过点 $(1,1)$。当 $\alpha>0$ 时，图像在第一象限内递增；当 $\alpha<0$ 时，图像在第一象限内递减，并以坐标轴为渐近线。

## 六、函数的零点

### 1. 零点的概念

对于函数 $y=f(x)$，使 $f(x)=0$ 的实数 $x$ 叫作函数的**零点**。函数的零点不是点，而是一个实数。

函数的零点、方程 $f(x)=0$ 的实根、函数图像与 $x$ 轴交点的横坐标，三者是同一件事的不同说法。

### 2. 零点存在定理

若函数 $f(x)$ 在闭区间 $[a,b]$ 上的图像是一条连续不断的曲线，且

$$
f(a)\cdot f(b)<0,
$$

则存在 $x_0\in(a,b)$，使得 $f(x_0)=0$。也就是说，函数在 $(a,b)$ 内至少有一个零点。

若 $f(x)$ 在 $[a,b]$ 上连续且单调，并且 $f(a)f(b)<0$，则 $f(x)$ 在 $(a,b)$ 内有且只有一个零点。

!!! note "定理的条件"
    零点存在定理只能判断“至少存在一个零点”，不能确定零点的个数。要判断个数，还需要结合单调性、极值或图像。

### 3. 二分法

对于在区间 $[a,b]$ 上连续且 $f(a)f(b)<0$ 的函数，可以通过不断取中点、判断符号来缩小零点所在区间，这种方法叫作**二分法**。

二分法的步骤：

1. 确定初始区间 $[a,b]$，使 $f(a)f(b)<0$；
2. 取中点 $m=\dfrac{a+b}{2}$，计算 $f(m)$；
3. 若 $f(m)=0$，则 $m$ 就是零点；
4. 若 $f(a)f(m)<0$，则零点在 $[a,m]$ 内，令 $b=m$；
5. 若 $f(m)f(b)<0$，则零点在 $[m,b]$ 内，令 $a=m$；
6. 重复上述步骤，直到区间长度满足精度要求。

## 七、典型例题

???+ example "例 1　求定义域"
    求函数 $f(x)=\dfrac{\sqrt{x+1}}{x-2}+\ln(3-x)$ 的定义域。

    **解**：由各部分有意义，得

    $$
    \begin{cases}
    x+1\geqslant0,\\
    x-2\neq0,\\
    3-x>0.
    \end{cases}
    $$

    解得 $x\geqslant-1$，$x\neq2$，$x<3$。因此定义域为

    $$
    [-1,2)\cup(2,3).
    $$

???+ example "例 2　证明单调性"
    证明函数 $f(x)=x+\dfrac{1}{x}$ 在 $[1,+\infty)$ 上单调递增。

    **证明**：任取 $x_1,x_2\in[1,+\infty)$，且 $x_1<x_2$，则

    $$
    \begin{aligned}
    f(x_1)-f(x_2)
    &=\left(x_1+\frac{1}{x_1}\right)-\left(x_2+\frac{1}{x_2}\right)\\
    &=(x_1-x_2)+\left(\frac{1}{x_1}-\frac{1}{x_2}\right)\\
    &=(x_1-x_2)\left(1-\frac{1}{x_1x_2}\right).
    \end{aligned}
    $$

    因为 $1\leqslant x_1<x_2$，所以 $x_1-x_2<0$，且 $x_1x_2>1$，从而

    $$
    1-\frac{1}{x_1x_2}>0.
    $$

    因此 $f(x_1)-f(x_2)<0$，即 $f(x_1)<f(x_2)$。所以 $f(x)$ 在 $[1,+\infty)$ 上单调递增。

???+ example "例 3　判断奇偶性"
    判断函数 $f(x)=x^3+x$ 的奇偶性。

    **解**：函数的定义域为 $\mathbf{R}$，关于原点对称。对任意 $x\in\mathbf{R}$，

    $$
    f(-x)=(-x)^3+(-x)=-x^3-x=-(x^3+x)=-f(x).
    $$

    所以 $f(x)$ 是奇函数。

???+ example "例 4　判断零点所在区间"
    判断函数 $f(x)=\mathrm{e}^x+2x-3$ 在区间 $(0,1)$ 内是否存在零点。

    **解**：函数 $f(x)$ 在 $[0,1]$ 上连续，且

    $$
    f(0)=\mathrm{e}^0+0-3=-2<0,
    $$

    $$
    f(1)=\mathrm{e}+2-3=\mathrm{e}-1>0.
    $$

    所以 $f(0)f(1)<0$。由零点存在定理，$f(x)$ 在 $(0,1)$ 内至少有一个零点。又因为 $\mathrm{e}^x$ 与 $2x-3$ 都在 $\mathbf{R}$ 上递增，所以 $f(x)$ 在 $\mathbf{R}$ 上递增，零点唯一。

## 八、易错点整理

- **定义域优先**：研究函数性质前，先求定义域；判断奇偶性前，先检查定义域是否关于原点对称。
- **单调区间不能并**：单调性必须相对于区间而言，不能用并集符号把两个单调区间连接起来。
- **奇偶性定义域**：定义域不关于原点对称的函数一定没有奇偶性。
- **分段函数**：分段函数是一个函数，求值时要注意自变量所在的范围。
- **零点不是点**：零点是实数，不是坐标点；说“零点为 $x=1$”比说“零点为 $(1,0)$”更准确。
