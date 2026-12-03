# 第五章 三角函数

本页面整理任意角与弧度制、三角函数的定义、诱导公式、三角函数的图像与性质，以及三角恒等变换的基本公式。三角函数是描述周期现象的基本模型，也是后续学习解三角形、向量与解析几何的重要工具。

## 一、任意角与弧度制

### 1. 任意角

角可以看作一条射线绕着它的端点旋转形成的图形。按逆时针方向旋转形成的角叫作**正角**，按顺时针方向旋转形成的角叫作**负角**，没有旋转时叫作**零角**。

在平面直角坐标系中，角的顶点与原点重合，始边与 $x$ 轴的非负半轴重合，此时角的终边落在第几象限，就说这个角是第几象限角。终边落在坐标轴上的角不属于任何象限。

与角 $\alpha$ 终边相同的角可以表示为

$$
\beta=\alpha+k\cdot360^\circ\quad(k\in\mathbf{Z}),
$$

用弧度制表示则为

$$
\beta=\alpha+2k\pi\quad(k\in\mathbf{Z}).
$$

### 2. 弧度制

长度等于半径长的圆弧所对的圆心角叫作 $1$ 弧度的角，记作 $1\ \mathrm{rad}$。

角度与弧度的换算关系为

$$
180^\circ=\pi\ \mathrm{rad},\qquad 1^\circ=\frac{\pi}{180}\ \mathrm{rad},\qquad 1\ \mathrm{rad}=\left(\frac{180}{\pi}\right)^\circ.
$$

设扇形的半径为 $r$，圆心角为 $\alpha$（弧度），弧长为 $l$，面积为 $S$，则

$$
l=\alpha r,\qquad S=\frac{1}{2}lr=\frac{1}{2}\alpha r^2.
$$

### 3. 特殊角

| 角度 | $0^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $180^\circ$ |
|:----:|:---------:|:----------:|:----------:|:----------:|:----------:|:-----------:|:-----------:|:-----------:|:-----------:|
| 弧度 | $0$ | $\dfrac{\pi}{6}$ | $\dfrac{\pi}{4}$ | $\dfrac{\pi}{3}$ | $\dfrac{\pi}{2}$ | $\dfrac{2\pi}{3}$ | $\dfrac{3\pi}{4}$ | $\dfrac{5\pi}{6}$ | $\pi$ |
| $\sin$ | $0$ | $\dfrac{1}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{\sqrt{3}}{2}$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ |
| $\cos$ | $1$ | $\dfrac{\sqrt{3}}{2}$ | $\dfrac{\sqrt{2}}{2}$ | $\dfrac{1}{2}$ | $0$ | $-\dfrac{1}{2}$ | $-\dfrac{\sqrt{2}}{2}$ | $-\dfrac{\sqrt{3}}{2}$ | $-1$ |
| $\tan$ | $0$ | $\dfrac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ | 不存在 | $-\sqrt{3}$ | $-1$ | $-\dfrac{\sqrt{3}}{3}$ | $0$ |

## 二、三角函数的概念

### 1. 单位圆定义

设角 $\alpha$ 的终边与单位圆交于点 $P(x,y)$，则

$$
\sin\alpha=y,\qquad \cos\alpha=x,\qquad \tan\alpha=\frac{y}{x}\quad(x\neq0).
$$

也就是说，角 $\alpha$ 的余弦是终边与单位圆交点的横坐标，正弦是纵坐标，正切是纵坐标与横坐标的比值。

<figure class="math-figure">
<svg viewBox="0 0 360 360" width="100%" style="max-width:360px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="单位圆与角 alpha 的正弦、余弦">
<defs>
<marker id="arrow-c5a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="180" x2="335" y2="180" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c5a)"/>
<line x1="180" y1="335" x2="180" y2="25" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c5a)"/>
<text x="324" y="172" font-size="13" fill="currentColor">x</text>
<text x="188" y="36" font-size="13" fill="currentColor">y</text>
<text x="166" y="198" font-size="13" fill="currentColor">O</text>
<circle cx="180" cy="180" r="120" fill="none" stroke="currentColor" stroke-width="1.5"/>
<line x1="180" y1="180" x2="271.9" y2="102.9" stroke="#1e88e5" stroke-width="2"/>
<line x1="271.9" y1="102.9" x2="271.9" y2="180" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<line x1="271.9" y1="102.9" x2="180" y2="102.9" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<circle cx="271.9" cy="102.9" r="4" fill="#e53935"/>
<text x="278" y="100" font-size="13" fill="currentColor">P(x,y)</text>
<path d="M 220 180 A 40 40 0 0 0 210.6 154.3" fill="none" stroke="#e53935" stroke-width="1.8"/>
<text x="224" y="168" font-size="14" fill="#e53935">α</text>
<text x="220" y="200" font-size="13" fill="#1e88e5">cos α</text>
<text x="190" y="142" font-size="13" fill="#1e88e5">sin α</text>
<text x="242" y="82" font-size="12" fill="currentColor">Ⅰ</text>
<text x="100" y="82" font-size="12" fill="currentColor">Ⅱ</text>
<text x="100" y="292" font-size="12" fill="currentColor">Ⅲ</text>
<text x="242" y="292" font-size="12" fill="currentColor">Ⅳ</text>
</svg>
<figcaption>图 1　单位圆定义。角 $\alpha$ 的终边与单位圆交于 $P(x,y)$，则 $\cos\alpha=x$，$\sin\alpha=y$。</figcaption>
</figure>

### 2. 三角函数值的符号

| 象限 | $\sin\alpha$ | $\cos\alpha$ | $\tan\alpha$ |
|:----:|:------------:|:------------:|:------------:|
| 第一象限 | $+$ | $+$ | $+$ |
| 第二象限 | $+$ | $-$ | $-$ |
| 第三象限 | $-$ | $-$ | $+$ |
| 第四象限 | $-$ | $+$ | $-$ |

记忆口诀：**一全正，二正弦，三正切，四余弦**。

### 3. 同角三角函数的基本关系

$$
\sin^2\alpha+\cos^2\alpha=1,
$$

$$
\tan\alpha=\frac{\sin\alpha}{\cos\alpha}\quad\left(\alpha\neq\frac{\pi}{2}+k\pi,\ k\in\mathbf{Z}\right).
$$

已知一个三角函数值，结合角所在的象限，可以利用平方关系求出另外两个三角函数值。

## 三、诱导公式

### 1. 常用诱导公式

| 角 | $\sin$ | $\cos$ | $\tan$ |
|:---:|:------:|:------:|:------:|
| $-\alpha$ | $-\sin\alpha$ | $\cos\alpha$ | $-\tan\alpha$ |
| $\pi-\alpha$ | $\sin\alpha$ | $-\cos\alpha$ | $-\tan\alpha$ |
| $\pi+\alpha$ | $-\sin\alpha$ | $-\cos\alpha$ | $\tan\alpha$ |
| $2\pi-\alpha$ | $-\sin\alpha$ | $\cos\alpha$ | $-\tan\alpha$ |
| $\dfrac{\pi}{2}-\alpha$ | $\cos\alpha$ | $\sin\alpha$ | $\cot\alpha$ |
| $\dfrac{\pi}{2}+\alpha$ | $\cos\alpha$ | $-\sin\alpha$ | $-\cot\alpha$ |

### 2. 记忆方法

诱导公式可以统一概括为“**奇变偶不变，符号看象限**”。

- 把角写成 $\dfrac{k\pi}{2}\pm\alpha$ 的形式；
- 若 $k$ 为奇数，函数名改变（正弦变余弦，余弦变正弦）；若 $k$ 为偶数，函数名不变；
- 符号按把 $\alpha$ 看作锐角时，原角所在象限中对应三角函数的符号确定。

!!! warning "符号判断"
    “符号看象限”看的是**原角**所在的象限，而不是变换后的角。判断时可以把 $\alpha$ 暂时看作锐角，这样不容易出错。

## 四、三角函数的图像与性质

### 1. 正弦函数与余弦函数

<figure class="math-figure">
<svg viewBox="0 0 560 300" width="100%" style="max-width:560px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="正弦函数与余弦函数的图像">
<defs>
<marker id="arrow-c5b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
<path d="M 0 0 L 10 5 L 0 10 z" fill="currentColor"/>
</marker>
</defs>
<line x1="30" y1="160" x2="535" y2="160" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c5b)"/>
<line x1="280" y1="290" x2="280" y2="25" stroke="currentColor" stroke-width="1.1" marker-end="url(#arrow-c5b)"/>
<line x1="41.2" y1="160" x2="41.2" y2="166" stroke="currentColor" stroke-width="1"/>
<line x1="160.6" y1="160" x2="160.6" y2="166" stroke="currentColor" stroke-width="1"/>
<line x1="399.4" y1="160" x2="399.4" y2="166" stroke="currentColor" stroke-width="1"/>
<line x1="518.8" y1="160" x2="518.8" y2="166" stroke="currentColor" stroke-width="1"/>
<line x1="280" y1="90" x2="286" y2="90" stroke="currentColor" stroke-width="1"/>
<line x1="280" y1="230" x2="286" y2="230" stroke="currentColor" stroke-width="1"/>
<text x="34" y="180" font-size="12" fill="currentColor">-2π</text>
<text x="150" y="180" font-size="12" fill="currentColor">-π</text>
<text x="268" y="180" font-size="12" fill="currentColor">O</text>
<text x="392" y="180" font-size="12" fill="currentColor">π</text>
<text x="510" y="180" font-size="12" fill="currentColor">2π</text>
<text x="288" y="94" font-size="12" fill="currentColor">1</text>
<text x="288" y="234" font-size="12" fill="currentColor">-1</text>
<path d="M 41.2 160.0 L 44.3 154.4 L 47.3 148.8 L 50.4 143.4 L 53.4 138.0 L 56.4 132.7 L 59.5 127.7 L 62.5 122.8 L 65.6 118.2 L 68.6 113.8 L 71.6 109.8 L 74.7 106.0 L 77.7 102.7 L 80.8 99.6 L 83.8 97.0 L 86.8 94.8 L 89.9 92.9 L 92.9 91.5 L 96.0 90.6 L 99.0 90.1 L 102.0 90.0 L 105.1 90.4 L 108.1 91.2 L 111.2 92.5 L 114.2 94.2 L 117.2 96.3 L 120.3 98.9 L 123.3 101.8 L 126.4 105.1 L 129.4 108.7 L 132.4 112.7 L 135.5 117.0 L 138.5 121.5 L 141.6 126.3 L 144.6 131.4 L 147.6 136.6 L 150.7 141.9 L 153.7 147.4 L 156.8 152.9 L 159.8 158.5 L 162.8 164.1 L 165.9 169.7 L 168.9 175.2 L 172.0 180.6 L 175.0 185.9 L 178.0 191.0 L 181.1 195.9 L 184.1 200.6 L 187.2 205.0 L 190.2 209.2 L 193.2 213.0 L 196.3 216.5 L 199.3 219.6 L 202.4 222.3 L 205.4 224.7 L 208.4 226.6 L 211.5 228.1 L 214.5 229.2 L 217.6 229.8 L 220.6 230.0 L 223.6 229.7 L 226.7 229.0 L 229.7 227.9 L 232.8 226.3 L 235.8 224.3 L 238.8 221.8 L 241.9 219.0 L 244.9 215.8 L 248.0 212.3 L 251.0 208.4 L 254.0 204.2 L 257.1 199.7 L 260.1 195.0 L 263.2 190.0 L 266.2 184.9 L 269.2 179.6 L 272.3 174.1 L 275.3 168.6 L 278.4 163.0 L 281.4 157.4 L 284.4 151.8 L 287.5 146.3 L 290.5 140.9 L 293.6 135.5 L 296.6 130.4 L 299.6 125.4 L 302.7 120.7 L 305.7 116.2 L 308.8 111.9 L 311.8 108.0 L 314.8 104.4 L 317.9 101.2 L 320.9 98.4 L 324.0 95.9 L 327.0 93.9 L 330.0 92.2 L 333.1 91.1 L 336.1 90.3 L 339.2 90.0 L 342.2 90.2 L 345.2 90.7 L 348.3 91.8 L 351.3 93.3 L 354.4 95.2 L 357.4 97.5 L 360.4 100.2 L 363.5 103.3 L 366.5 106.7 L 369.6 110.5 L 372.6 114.6 L 375.6 119.1 L 378.7 123.7 L 381.7 128.6 L 384.8 133.7 L 387.8 139.0 L 390.8 144.4 L 393.9 149.9 L 396.9 155.5 L 400.0 161.1 L 403.0 166.7 L 406.0 172.2 L 409.1 177.7 L 412.1 183.0 L 415.2 188.2 L 418.2 193.3 L 421.2 198.1 L 424.3 202.7 L 427.3 207.0 L 430.4 211.0 L 433.4 214.6 L 436.4 217.9 L 439.5 220.9 L 442.5 223.5 L 445.6 225.6 L 448.6 227.4 L 451.6 228.7 L 454.7 229.5 L 457.7 230.0 L 460.8 229.9 L 463.8 229.5 L 466.8 228.5 L 469.9 227.2 L 472.9 225.4 L 476.0 223.2 L 479.0 220.6 L 482.0 217.6 L 485.1 214.2 L 488.1 210.5 L 491.2 206.5 L 494.2 202.2 L 497.2 197.6 L 500.3 192.7 L 503.3 187.7 L 506.4 182.4 L 509.4 177.1 L 512.4 171.6 L 515.5 166.0 L 518.5 160.4" fill="none" stroke="#1e88e5" stroke-width="2.2"/>
<path d="M 41.2 90.0 L 44.3 90.2 L 47.3 90.9 L 50.4 92.0 L 53.4 93.6 L 56.4 95.5 L 59.5 97.9 L 62.5 100.7 L 65.6 103.9 L 68.6 107.4 L 71.6 111.2 L 74.7 115.4 L 77.7 119.9 L 80.8 124.6 L 83.8 129.5 L 86.8 134.6 L 89.9 139.9 L 92.9 145.4 L 96.0 150.9 L 99.0 156.4 L 102.0 162.0 L 105.1 167.6 L 108.1 173.2 L 111.2 178.6 L 114.2 184.0 L 117.2 189.1 L 120.3 194.1 L 123.3 198.9 L 126.4 203.4 L 129.4 207.7 L 132.4 211.6 L 135.5 215.2 L 138.5 218.5 L 141.6 221.4 L 144.6 223.9 L 147.6 226.0 L 150.7 227.6 L 153.7 228.8 L 156.8 229.6 L 159.8 230.0 L 162.8 229.9 L 165.9 229.3 L 168.9 228.3 L 172.0 226.9 L 175.0 225.0 L 178.0 222.8 L 181.1 220.1 L 184.1 217.0 L 187.2 213.6 L 190.2 209.8 L 193.2 205.8 L 196.3 201.4 L 199.3 196.7 L 202.4 191.9 L 205.4 186.8 L 208.4 181.5 L 211.5 176.1 L 214.5 170.6 L 217.6 165.1 L 220.6 159.5 L 223.6 153.9 L 226.7 148.3 L 229.7 142.8 L 232.8 137.5 L 235.8 132.3 L 238.8 127.2 L 241.9 122.4 L 244.9 117.8 L 248.0 113.4 L 251.0 109.4 L 254.0 105.7 L 257.1 102.4 L 260.1 99.4 L 263.2 96.8 L 266.2 94.6 L 269.2 92.8 L 272.3 91.4 L 275.3 90.5 L 278.4 90.1 L 281.4 90.0 L 284.4 90.5 L 287.5 91.4 L 290.5 92.7 L 293.6 94.4 L 296.6 96.6 L 299.6 99.1 L 302.7 102.1 L 305.7 105.4 L 308.8 109.1 L 311.8 113.1 L 314.8 117.4 L 317.9 122.0 L 320.9 126.8 L 324.0 131.8 L 327.0 137.1 L 330.0 142.4 L 333.1 147.9 L 336.1 153.4 L 339.2 159.0 L 342.2 164.6 L 345.2 170.2 L 348.3 175.7 L 351.3 181.1 L 354.4 186.4 L 357.4 191.5 L 360.4 196.4 L 363.5 201.0 L 366.5 205.4 L 369.6 209.5 L 372.6 213.3 L 375.6 216.8 L 378.7 219.9 L 381.7 222.6 L 384.8 224.9 L 387.8 226.8 L 390.8 228.2 L 393.9 229.3 L 396.9 229.9 L 400.0 230.0 L 403.0 229.7 L 406.0 228.9 L 409.1 227.7 L 412.1 226.1 L 415.2 224.1 L 418.2 221.6 L 421.2 218.7 L 424.3 215.5 L 427.3 211.9 L 430.4 208.0 L 433.4 203.8 L 436.4 199.3 L 439.5 194.5 L 442.5 189.5 L 445.6 184.4 L 448.6 179.0 L 451.6 173.6 L 454.7 168.1 L 457.7 162.5 L 460.8 156.9 L 463.8 151.3 L 466.8 145.8 L 469.9 140.4 L 472.9 135.1 L 476.0 129.9 L 479.0 124.9 L 482.0 120.2 L 485.1 115.7 L 488.1 111.6 L 491.2 107.7 L 494.2 104.1 L 497.2 100.9 L 500.3 98.1 L 503.3 95.7 L 506.4 93.7 L 509.4 92.1 L 512.4 91.0 L 515.5 90.3 L 518.5 90.0" fill="none" stroke="#e53935" stroke-width="2.2"/>
<line x1="60" y1="42" x2="92" y2="42" stroke="#1e88e5" stroke-width="2.2"/>
<text x="98" y="47" font-size="13" fill="#1e88e5">y=sin x</text>
<line x1="180" y1="42" x2="212" y2="42" stroke="#e53935" stroke-width="2.2"/>
<text x="218" y="47" font-size="13" fill="#e53935">y=cos x</text>
</svg>
<figcaption>图 2　正弦函数与余弦函数的图像。正弦曲线与余弦曲线形状相同，只是左右平移了 $\dfrac{\pi}{2}$ 个单位。</figcaption>
</figure>

正弦函数、余弦函数、正切函数的性质如下。

| 性质 | $y=\sin x$ | $y=\cos x$ | $y=\tan x$ |
|:-----|:-----------|:-----------|:-----------|
| 定义域 | $\mathbf{R}$ | $\mathbf{R}$ | $x\neq\dfrac{\pi}{2}+k\pi$ |
| 值域 | $[-1,1]$ | $[-1,1]$ | $\mathbf{R}$ |
| 周期 | $2\pi$ | $2\pi$ | $\pi$ |
| 奇偶性 | 奇函数 | 偶函数 | 奇函数 |
| 单调递增区间 | $\left[-\dfrac{\pi}{2}+2k\pi,\dfrac{\pi}{2}+2k\pi\right]$ | $[-\pi+2k\pi,2k\pi]$ | $\left(-\dfrac{\pi}{2}+k\pi,\dfrac{\pi}{2}+k\pi\right)$ |
| 零点 | $x=k\pi$ | $x=\dfrac{\pi}{2}+k\pi$ | $x=k\pi$ |

其中 $k\in\mathbf{Z}$。

### 2. 函数 $y=A\sin(\omega x+\varphi)$

对于函数

$$
y=A\sin(\omega x+\varphi)\quad(A>0,\ \omega>0),
$$

- $A$ 叫作振幅，函数的最大值为 $A$，最小值为 $-A$；
- 周期 $T=\dfrac{2\pi}{\omega}$；
- 频率 $f=\dfrac{1}{T}=\dfrac{\omega}{2\pi}$；
- $\omega x+\varphi$ 叫作相位，$\varphi$ 叫作初相。

作 $y=A\sin(\omega x+\varphi)$ 的图像时，常用“五点法”：令 $\omega x+\varphi$ 分别取 $0,\dfrac{\pi}{2},\pi,\dfrac{3\pi}{2},2\pi$，求出对应的 $x$ 与 $y$，再描点连线。

## 五、三角恒等变换

### 1. 两角和与差公式

$$
\sin(\alpha\pm\beta)=\sin\alpha\cos\beta\pm\cos\alpha\sin\beta,
$$

$$
\cos(\alpha\pm\beta)=\cos\alpha\cos\beta\mp\sin\alpha\sin\beta,
$$

$$
\tan(\alpha\pm\beta)=\frac{\tan\alpha\pm\tan\beta}{1\mp\tan\alpha\tan\beta}.
$$

### 2. 二倍角公式

$$
\sin 2\alpha=2\sin\alpha\cos\alpha,
$$

$$
\cos 2\alpha=\cos^2\alpha-\sin^2\alpha=2\cos^2\alpha-1=1-2\sin^2\alpha,
$$

$$
\tan 2\alpha=\frac{2\tan\alpha}{1-\tan^2\alpha}.
$$

### 3. 辅助角公式

$$
a\sin x+b\cos x=\sqrt{a^2+b^2}\sin(x+\varphi),
$$

其中 $\varphi$ 满足

$$
\cos\varphi=\frac{a}{\sqrt{a^2+b^2}},\qquad \sin\varphi=\frac{b}{\sqrt{a^2+b^2}}.
$$

辅助角公式常用于求三角函数的最值、周期和单调区间。更完整的公式整理可参考[三角恒等变换公式](../../Trigonometric-identities.md)。

## 六、典型例题

???+ example "例 1　同角三角函数关系"
    已知 $\sin\alpha=\dfrac{3}{5}$，且 $\alpha\in\left(\dfrac{\pi}{2},\pi\right)$，求 $\cos\alpha$ 与 $\tan\alpha$。

    **解**：由 $\sin^2\alpha+\cos^2\alpha=1$，得

    $$
    \cos^2\alpha=1-\left(\frac{3}{5}\right)^2=\frac{16}{25}.
    $$

    因为 $\alpha$ 在第二象限，所以 $\cos\alpha<0$，故

    $$
    \cos\alpha=-\frac{4}{5}.
    $$

    于是

    $$
    \tan\alpha=\frac{\sin\alpha}{\cos\alpha}=\frac{3/5}{-4/5}=-\frac{3}{4}.
    $$

???+ example "例 2　利用和角公式求值"
    求 $\sin 75^\circ$ 的值。

    **解**：

    $$
    \begin{aligned}
    \sin 75^\circ
    &=\sin(45^\circ+30^\circ)\\
    &=\sin45^\circ\cos30^\circ+\cos45^\circ\sin30^\circ\\
    &=\frac{\sqrt{2}}{2}\cdot\frac{\sqrt{3}}{2}+\frac{\sqrt{2}}{2}\cdot\frac{1}{2}\\
    &=\frac{\sqrt{6}+\sqrt{2}}{4}.
    \end{aligned}
    $$

???+ example "例 3　诱导公式化简"
    化简 $\sin(\pi-\alpha)+\cos\left(\dfrac{\pi}{2}+\alpha\right)$。

    **解**：由诱导公式，

    $$
    \sin(\pi-\alpha)=\sin\alpha,\qquad \cos\left(\frac{\pi}{2}+\alpha\right)=-\sin\alpha.
    $$

    所以原式 $=\sin\alpha-\sin\alpha=0$。

???+ example "例 4　解三角不等式"
    在区间 $[0,2\pi]$ 内解不等式 $\sin x\geqslant\dfrac{1}{2}$。

    **解**：在 $[0,2\pi]$ 上，$\sin x=\dfrac{1}{2}$ 的解为

    $$
    x=\frac{\pi}{6}\quad\text{或}\quad x=\frac{5\pi}{6}.
    $$

    结合正弦函数的图像，$\sin x\geqslant\dfrac{1}{2}$ 的解集为

    $$
    \left[\frac{\pi}{6},\frac{5\pi}{6}\right].
    $$

## 七、易错点整理

- **象限符号**：已知一个三角函数值求另外两个时，要先根据角所在象限确定符号。
- **诱导公式**：注意“奇变偶不变，符号看象限”，不要只改变函数名而忘记符号。
- **周期**：$y=\tan x$ 的周期是 $\pi$，不是 $2\pi$；$y=A\sin(\omega x+\varphi)$ 的周期是 $\dfrac{2\pi}{\omega}$。
- **定义域**：正切函数在 $x=\dfrac{\pi}{2}+k\pi$ 处无定义，研究性质时不要遗漏。
- **图像变换**：先平移后伸缩与先伸缩后平移，平移量不同，解题时要明确变换顺序。
