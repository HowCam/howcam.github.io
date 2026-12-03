# 第八章 立体几何初步

本页面整理空间几何体的结构、表面积与体积，点、直线、平面之间的位置关系，平行与垂直的判定和性质，以及空间角与距离的基本求法。立体几何的关键是建立空间想象能力，并学会把空间问题转化为平面问题。

## 一、空间几何体

### 1. 多面体与旋转体

| 类别 | 常见几何体 | 主要特征 |
|:----:|:-----------|:---------|
| 多面体 | 棱柱、棱锥、棱台 | 由平面多边形围成 |
| 旋转体 | 圆柱、圆锥、圆台、球 | 由平面图形旋转形成 |

**棱柱**：有两个面互相平行，其余各面都是四边形，并且每相邻两个四边形的公共边都互相平行。

**棱锥**：有一个面是多边形，其余各面都是有一个公共顶点的三角形。

**棱台**：用平行于棱锥底面的平面去截棱锥，底面与截面之间的部分。

### 2. 表面积与体积

| 几何体 | 侧面积 | 表面积 | 体积 |
|:------:|:-------|:-------|:-----|
| 直棱柱 | $S_{\text{侧}}=ch$ | $S_{\text{表}}=S_{\text{侧}}+2S_{\text{底}}$ | $V=Sh$ |
| 棱锥 | 各侧面面积之和 | $S_{\text{表}}=S_{\text{侧}}+S_{\text{底}}$ | $V=\dfrac{1}{3}Sh$ |
| 棱台 | 各侧面面积之和 | $S_{\text{表}}=S_{\text{侧}}+S_{\text{上}}+S_{\text{下}}$ | $V=\dfrac{1}{3}h(S_1+S_2+\sqrt{S_1S_2})$ |
| 圆柱 | $S_{\text{侧}}=2\pi rh$ | $S_{\text{表}}=2\pi r^2+2\pi rh$ | $V=\pi r^2h$ |
| 圆锥 | $S_{\text{侧}}=\pi rl$ | $S_{\text{表}}=\pi r^2+\pi rl$ | $V=\dfrac{1}{3}\pi r^2h$ |
| 圆台 | $S_{\text{侧}}=\pi(r_1+r_2)l$ | $S_{\text{表}}=\pi r_1^2+\pi r_2^2+\pi(r_1+r_2)l$ | $V=\dfrac{1}{3}\pi h(r_1^2+r_1r_2+r_2^2)$ |
| 球 | —— | $S=4\pi R^2$ | $V=\dfrac{4}{3}\pi R^3$ |

其中 $c$ 为底面周长，$h$ 为高，$S$ 为底面积，$r$ 为底面半径，$l$ 为母线长，$R$ 为球半径。

<figure class="math-figure">
<svg viewBox="0 0 560 250" width="100%" style="max-width:560px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="圆柱、圆锥与球的示意图">
<ellipse cx="100" cy="70" rx="45" ry="14" fill="none" stroke="currentColor" stroke-width="1.6"/>
<line x1="55" y1="70" x2="55" y2="190" stroke="currentColor" stroke-width="1.6"/>
<line x1="145" y1="70" x2="145" y2="190" stroke="currentColor" stroke-width="1.6"/>
<ellipse cx="100" cy="190" rx="45" ry="14" fill="none" stroke="currentColor" stroke-width="1.6"/>
<text x="76" y="226" font-size="14" fill="currentColor">圆柱</text>
<line x1="280" y1="50" x2="230" y2="190" stroke="currentColor" stroke-width="1.6"/>
<line x1="280" y1="50" x2="330" y2="190" stroke="currentColor" stroke-width="1.6"/>
<ellipse cx="280" cy="190" rx="50" ry="15" fill="none" stroke="currentColor" stroke-width="1.6"/>
<text x="256" y="226" font-size="14" fill="currentColor">圆锥</text>
<circle cx="450" cy="130" r="55" fill="none" stroke="currentColor" stroke-width="1.6"/>
<ellipse cx="450" cy="130" rx="55" ry="16" fill="none" stroke="currentColor" stroke-dasharray="4 4" opacity="0.6"/>
<text x="430" y="226" font-size="14" fill="currentColor">球</text>
</svg>
<figcaption>图 1　圆柱、圆锥与球的示意图。旋转体的表面积与体积公式多与底面半径、高和母线长有关。</figcaption>
</figure>

## 二、点、直线、平面的位置关系

### 1. 基本事实

- 过不在一条直线上的三个点，有且只有一个平面；
- 如果一条直线上的两个点在一个平面内，那么这条直线在这个平面内；
- 如果两个不重合的平面有一个公共点，那么它们有且只有一条过该点的公共直线；
- 平行于同一条直线的两条直线互相平行；
- 如果两个角的两条边分别对应平行，那么这两个角相等或互补。

### 2. 空间中直线与直线的位置关系

| 位置关系 | 特征 |
|:---------|:-----|
| 相交 | 有且只有一个公共点，共面 |
| 平行 | 没有公共点，共面 |
| 异面 | 没有公共点，不同在任何一个平面内 |

<figure class="math-figure">
<svg viewBox="0 0 420 330" width="100%" style="max-width:420px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="正方体中的异面直线">
<polygon points="80,240 240,240 240,120 80,120" fill="currentColor" opacity="0.04"/>
<polygon points="80,120 240,120 320,60 160,60" fill="currentColor" opacity="0.06"/>
<polygon points="240,240 320,180 320,60 240,120" fill="currentColor" opacity="0.05"/>
<line x1="80" y1="240" x2="240" y2="240" stroke="#1e88e5" stroke-width="2.6"/>
<line x1="240" y1="240" x2="240" y2="120" stroke="currentColor" stroke-width="1.6"/>
<line x1="240" y1="120" x2="80" y2="120" stroke="currentColor" stroke-width="1.6"/>
<line x1="80" y1="120" x2="80" y2="240" stroke="currentColor" stroke-width="1.6"/>
<line x1="160" y1="180" x2="320" y2="180" stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="320" y1="180" x2="320" y2="60" stroke="currentColor" stroke-width="1.6"/>
<line x1="320" y1="60" x2="160" y2="60" stroke="currentColor" stroke-width="1.6"/>
<line x1="160" y1="60" x2="160" y2="180" stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="80" y1="240" x2="160" y2="180" stroke="currentColor" stroke-width="1.4" stroke-dasharray="5 4"/>
<line x1="240" y1="240" x2="320" y2="180" stroke="currentColor" stroke-width="1.6"/>
<line x1="240" y1="120" x2="320" y2="60" stroke="#e53935" stroke-width="2.6"/>
<line x1="80" y1="120" x2="160" y2="60" stroke="currentColor" stroke-width="1.6"/>
<circle cx="80" cy="240" r="3" fill="currentColor"/>
<circle cx="240" cy="240" r="3" fill="currentColor"/>
<circle cx="240" cy="120" r="3" fill="currentColor"/>
<circle cx="80" cy="120" r="3" fill="currentColor"/>
<circle cx="160" cy="180" r="3" fill="currentColor"/>
<circle cx="320" cy="180" r="3" fill="currentColor"/>
<circle cx="320" cy="60" r="3" fill="currentColor"/>
<circle cx="160" cy="60" r="3" fill="currentColor"/>
<text x="66" y="258" font-size="13" fill="currentColor">A</text>
<text x="244" y="258" font-size="13" fill="currentColor">B</text>
<text x="246" y="116" font-size="13" fill="currentColor">C</text>
<text x="62" y="116" font-size="13" fill="currentColor">D</text>
<text x="148" y="196" font-size="13" fill="currentColor">A₁</text>
<text x="324" y="196" font-size="13" fill="currentColor">B₁</text>
<text x="324" y="56" font-size="13" fill="currentColor">C₁</text>
<text x="144" y="56" font-size="13" fill="currentColor">D₁</text>
<text x="120" y="300" font-size="13" fill="#1e88e5">AB</text>
<text x="278" y="114" font-size="13" fill="#e53935">CC₁</text>
<text x="90" y="318" font-size="13" fill="currentColor">AB 与 CC₁ 是异面直线</text>
</svg>
<figcaption>图 2　正方体中的异面直线。直线 $AB$ 与 $CC_1$ 既不平行，也不相交，它们不同在任何一个平面内。</figcaption>
</figure>

### 3. 直线与平面、平面与平面的位置关系

| 关系 | 位置关系 |
|:-----|:---------|
| 直线与平面 | 直线在平面内、直线与平面相交、直线与平面平行 |
| 平面与平面 | 两个平面平行、两个平面相交 |

## 三、平行的判定与性质

### 1. 直线与平面平行

**判定定理**：平面外一条直线与此平面内的一条直线平行，则该直线与此平面平行。

$$
a\not\subset\alpha,\quad b\subset\alpha,\quad a\parallel b\Longrightarrow a\parallel\alpha.
$$

**性质定理**：一条直线与一个平面平行，如果过该直线的平面与此平面相交，那么该直线与交线平行。

$$
a\parallel\alpha,\quad a\subset\beta,\quad \alpha\cap\beta=b\Longrightarrow a\parallel b.
$$

### 2. 平面与平面平行

**判定定理**：一个平面内的两条相交直线与另一个平面平行，则这两个平面平行。

$$
a\subset\alpha,\quad b\subset\alpha,\quad a\cap b=P,\quad a\parallel\beta,\quad b\parallel\beta\Longrightarrow\alpha\parallel\beta.
$$

**性质定理**：两个平面平行，如果第三个平面与它们都相交，那么两条交线平行。

$$
\alpha\parallel\beta,\quad \alpha\cap\gamma=a,\quad \beta\cap\gamma=b\Longrightarrow a\parallel b.
$$

!!! tip "证明思路"
    证明线面平行，通常在平面内找一条与已知直线平行的直线；证明面面平行，通常在一个平面内找两条相交直线，分别平行于另一个平面。

## 四、垂直的判定与性质

### 1. 直线与平面垂直

**判定定理**：一条直线与一个平面内的两条相交直线都垂直，则该直线与此平面垂直。

$$
m\subset\alpha,\quad n\subset\alpha,\quad m\cap n=P,\quad l\perp m,\quad l\perp n\Longrightarrow l\perp\alpha.
$$

**性质定理**：垂直于同一个平面的两条直线平行。

<figure class="math-figure">
<svg viewBox="0 0 420 300" width="100%" style="max-width:420px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="直线与平面垂直">
<polygon points="50,210 250,250 370,180 170,140" fill="currentColor" opacity="0.06" stroke="currentColor" stroke-width="1.4"/>
<line x1="210" y1="60" x2="210" y2="240" stroke="#1e88e5" stroke-width="2.4"/>
<line x1="120" y1="217" x2="300" y2="173" stroke="currentColor" stroke-width="1.4"/>
<circle cx="210" cy="195" r="3.5" fill="#e53935"/>
<text x="216" y="190" font-size="13" fill="currentColor">O</text>
<text x="216" y="80" font-size="14" fill="#1e88e5">l</text>
<text x="70" y="235" font-size="14" fill="currentColor">α</text>
<text x="230" y="278" font-size="13" fill="currentColor">l⊥α</text>
<path d="M 210 183 L 222 180 L 222 192" fill="none" stroke="currentColor" stroke-width="1.1"/>
</svg>
<figcaption>图 3　直线与平面垂直。若直线 $l$ 垂直于平面 $\alpha$ 内的两条相交直线，则 $l\perp\alpha$。</figcaption>
</figure>

### 2. 平面与平面垂直

**判定定理**：一个平面过另一个平面的垂线，则这两个平面垂直。

$$
l\perp\beta,\quad l\subset\alpha\Longrightarrow\alpha\perp\beta.
$$

**性质定理**：两个平面垂直，如果一个平面内有一条直线垂直于它们的交线，那么这条直线垂直于另一个平面。

### 3. 二面角

从一条直线出发的两个半平面所组成的图形叫作**二面角**，这条直线叫作二面角的棱，两个半平面叫作二面角的面。

以二面角的棱上任意一点为端点，在两个半平面内分别作垂直于棱的射线，这两条射线所成的角叫作二面角的**平面角**。二面角的大小可以用它的平面角来度量，范围是 $[0^\circ,180^\circ]$。

<figure class="math-figure">
<svg viewBox="0 0 460 300" width="100%" style="max-width:460px" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="二面角及其平面角">
<polygon points="80,230 420,230 360,190 20,190" fill="currentColor" opacity="0.06" stroke="currentColor" stroke-width="1.3"/>
<polygon points="80,230 420,230 420,80 80,80" fill="currentColor" opacity="0.04" stroke="currentColor" stroke-width="1.3"/>
<line x1="80" y1="230" x2="420" y2="230" stroke="currentColor" stroke-width="2"/>
<line x1="250" y1="230" x2="170" y2="205" stroke="#1e88e5" stroke-width="2"/>
<line x1="250" y1="230" x2="250" y2="120" stroke="#e53935" stroke-width="2"/>
<path d="M 207 217 A 45 45 0 0 0 250 185" fill="none" stroke="#2e7d32" stroke-width="1.8"/>
<text x="216" y="205" font-size="14" fill="#2e7d32">θ</text>
<text x="154" y="200" font-size="13" fill="#1e88e5">A</text>
<text x="256" y="112" font-size="13" fill="#e53935">B</text>
<text x="248" y="250" font-size="13" fill="currentColor">O</text>
<text x="300" y="276" font-size="13" fill="currentColor">二面角 α-l-β</text>
</svg>
<figcaption>图 4　二面角及其平面角。在棱上取点 $O$，分别在两个半平面内作垂直于棱的射线 $OA$、$OB$，则 $\angle AOB$ 就是二面角的平面角。</figcaption>
</figure>

## 五、空间角与距离

### 1. 空间角

| 角的类型 | 定义 | 范围 |
|:---------|:-----|:-----|
| 异面直线所成角 | 通过平移使两条直线相交，所得锐角或直角 | $(0^\circ,90^\circ]$ |
| 直线与平面所成角 | 斜线与它在平面内的射影所成的角 | $[0^\circ,90^\circ]$ |
| 二面角 | 两个半平面所成的角 | $[0^\circ,180^\circ]$ |

求异面直线所成角的关键是“平移”：把其中一条直线平移到与另一条直线相交的位置。求线面角的关键是找射影：过斜线上一点作平面的垂线，连接垂足与斜足即可。

### 2. 空间距离

常见的空间距离包括点到直线的距离、点到平面的距离、直线到平面的距离、平面到平面的距离。

求点到平面的距离，常用两种方法：

- **垂线法**：过点作平面的垂线，求出垂线段的长度；
- **等体积法**：把点到平面的距离看作某个三棱锥的高，通过体积相等列方程求解。

!!! tip "等体积法"
    等体积法不需要作出垂线，特别适合求三棱锥的高或点到平面的距离。关键是选择合适的底面，使底面积容易计算。

## 六、典型例题

???+ example "例 1　证明线面平行"
    在正方体 $ABCD-A_1B_1C_1D_1$ 中，证明 $A_1B_1\parallel$ 平面 $ABCD$。

    **证明**：在正方体中，$A_1B_1\parallel AB$。又因为 $AB\subset$ 平面 $ABCD$，且 $A_1B_1\not\subset$ 平面 $ABCD$，所以由线面平行的判定定理，

    $$
    A_1B_1\parallel\text{平面 }ABCD.
    $$

???+ example "例 2　求异面直线所成角"
    在正方体 $ABCD-A_1B_1C_1D_1$ 中，求异面直线 $AB$ 与 $CC_1$ 所成的角。

    **解**：在正方体中，$AB\perp BC$，$CC_1\perp$ 平面 $ABCD$，所以 $CC_1\perp AB$。

    因此异面直线 $AB$ 与 $CC_1$ 所成的角为 $90^\circ$。

???+ example "例 3　圆锥的表面积与体积"
    已知圆锥的底面半径为 $3$，高为 $4$，求它的侧面积和体积。

    **解**：圆锥的母线长为

    $$
    l=\sqrt{r^2+h^2}=\sqrt{3^2+4^2}=5.
    $$

    所以侧面积为

    $$
    S_{\text{侧}}=\pi rl=\pi\times3\times5=15\pi.
    $$

    体积为

    $$
    V=\frac{1}{3}\pi r^2h=\frac{1}{3}\pi\times3^2\times4=12\pi.
    $$

## 七、易错点整理

- **异面直线**：异面直线既不平行也不相交，证明异面通常用反证法。
- **线面平行条件**：判定线面平行时，必须强调直线在平面外。
- **面面平行条件**：判定面面平行时，平面内的两条直线必须相交。
- **线面垂直条件**：判定线面垂直时，平面内的两条直线必须相交。
- **二面角范围**：二面角的平面角范围是 $[0^\circ,180^\circ]$，而异面直线所成角范围是 $(0^\circ,90^\circ]$。
- **体积公式**：锥体体积要乘 $\dfrac{1}{3}$，台体体积不要漏掉 $\sqrt{S_1S_2}$ 项。
