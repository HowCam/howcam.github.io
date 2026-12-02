# 整理与提升

## 第一章知识网络

### 知识框架

<div class="mermaid">
graph TB
    A[第一章 化学反应的热效应] --> B[第一节 反应热]
    A --> C[第二节 反应热的计算]
    B --> B1[反应热 焓变]
    B --> B2[热化学方程式]
    B --> B3[燃烧热]
    B1 --> B11[体系与环境]
    B1 --> B12[内能与焓]
    B1 --> B13[化学键与能量变化]
    B2 --> B21[书写要点]
    B2 --> B22[每摩尔反应]
    B3 --> B31[定义与条件]
    B3 --> B32[常见燃料燃烧热]
    C --> C1[盖斯定律]
    C --> C2[反应热的计算]
    C1 --> C11[只与始态终态有关]
    C1 --> C12[逆反应与方程式加减]
    C2 --> C21[书写热化学方程式]
    C2 --> C22[一定量物质燃烧放热]
    C2 --> C23[由键能计算反应热]
</div>

### 重点知识梳理

#### 1. 化学反应中能量变化的认识视角

| 视角 | 内容 |
|------|------|
| 物质变化 | 遵循质量守恒定律 |
| 能量变化 | 遵循能量守恒定律 |
| 关系的表示 | 热化学方程式 |
| 定量表征 | 等温等压下，反应热可用焓变 $\Delta H$ 表示 |
| 研究目的 | 认识反应是吸热还是放热，吸收或放出热量的多少 |

#### 2. 反应热与焓变

| 项目 | 放热反应 | 吸热反应 |
|------|----------|----------|
| 举例 | $\ce{H2 + Cl2 -> 2HCl}$ | $\ce{H2O(g) -> H2(g) + \frac{1}{2}O2(g)}$ |
| 体系与环境间的热交换 | 体系放热给环境 | 体系从环境吸热 |
| 体系内能变化的主要原因 | 断键吸收的能量 < 成键释放的能量 | 断键吸收的能量 > 成键释放的能量 |
| 符号表征 | $\Delta H<0$ | $\Delta H>0$ |

| 概念 | 要点 |
|------|------|
| 反应热 | 等温条件下，体系向环境释放或从环境吸收的热量 |
| 焓 $H$ | 与内能有关的物理量，用于描述等压条件下的反应热 |
| 焓变 $\Delta H$ | 等压条件下反应热；常用单位 $\mathrm{kJ\cdot mol^{-1}}$（每摩尔反应） |

#### 3. 热化学方程式

| 书写要点 | 说明 |
|----------|------|
| 注明温度和压强 | 常用数据为 25 ℃、101 kPa，可不特别注明 |
| 注明聚集状态 | 状态不同，$\Delta H$ 不同 |
| 计量数可为分数 | $\Delta H$ 必须与化学方程式一一对应 |
| 逆反应 | $\Delta H$ 变号，数值不变 |

示例：

$$\ce{H2(g) + Cl2(g) -> 2HCl(g)}\quad \Delta H=-184.6\ \mathrm{kJ/mol}$$

$$\ce{\frac{1}{2}H2(g) + \frac{1}{2}Cl2(g) -> HCl(g)}\quad \Delta H=-92.3\ \mathrm{kJ/mol}$$

#### 4. 燃烧热

| 项目 | 内容 |
|------|------|
| 定义 | 101 kPa 时，1 mol 纯物质完全燃烧生成指定产物时放出的热量 |
| 单位 | $\mathrm{kJ/mol}$ |
| 指定产物 | $\ce{CO2(g)}$、$\ce{H2O(l)}$、$\ce{SO2(g)}$、$\ce{N2(g)}$ 等 |
| 符号 | 放热为负值 |

| 物质 | $\Delta H$ / $\mathrm{kJ\cdot mol^{-1}}$ |
|------|------|
| $\ce{H2}$ | $-285.8$ |
| $\ce{C}$（石墨） | $-393.5$ |
| $\ce{CH4}$ | $-890.3$ |
| $\ce{C8H18}$ | $-5518$ |
| 软脂酸 | $-9977$ |

#### 5. 盖斯定律

| 项目 | 内容 |
|------|------|
| 内容 | 一个化学反应，不管是一步完成还是分几步完成，其反应热相同 |
| 实质 | 反应热只与体系的始态和终态有关，与途径无关 |
| 意义 | 可间接计算不能直接测定的反应热 |
| 推论 1 | 逆反应的 $\Delta H$ 变号 |
| 推论 2 | 方程式相加减，$\Delta H$ 相应相加减 |

---

## 典型例题

???+ success "例题1"

    在 25 ℃和 101 kPa 下，1 g $\ce{H2}$ 燃烧生成液态水放出 142.9 kJ 的热量，则下列热化学方程式中书写正确的是（　）

    A. $\ce{2H2(g) + O2(g) -> 2H2O(l)}\quad \Delta H=-142.9\ \mathrm{kJ/mol}$

    B. $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-285.8\ \mathrm{kJ/mol}$

    C. $\ce{2H2(g) + O2(g) -> 2H2O(g)}\quad \Delta H=-571.6\ \mathrm{kJ/mol}$

    D. $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(g)}\quad \Delta H=+285.8\ \mathrm{kJ/mol}$

    **答案**：B

    **解析**：1 g $\ce{H2}$ 燃烧生成液态水放出 142.9 kJ，故 1 mol（2 g）$\ce{H2}$ 生成 1 mol $\ce{H2O(l)}$ 放出 $142.9\times 2=285.8$ kJ，放热反应 $\Delta H$ 为负值，且化学计量数与 $\Delta H$ 一一对应，故 B 正确。A 项系数扩大 2 倍而 $\Delta H$ 未变；C、D 项生成物状态为 $\ce{H2O(g)}$，$\Delta H$ 应为 $-241.8\ \mathrm{kJ/mol}$。

???+ success "例题2"

    已知：

    ① $\ce{C(s) + O2(g) -> CO2(g)}\quad \Delta H_1=-393.5\ \mathrm{kJ/mol}$

    ② $\ce{2Mg(s) + O2(g) -> 2MgO(s)}\quad \Delta H_2=-1203.4\ \mathrm{kJ/mol}$

    写出 Mg 与 $\ce{CO2}$ 反应的热化学方程式。

    **答案**：$\ce{Mg(s) + CO2(g) -> MgO(s) + C(s)}\quad \Delta H=-208.2\ \mathrm{kJ/mol}$

    **解析**：把目标反应拆成已知反应——将②除以 2 得 $\ce{Mg(s) + \frac{1}{2}O2(g) -> MgO(s)}\quad \Delta H=-601.7\ \mathrm{kJ/mol}$；将①逆向得 $\ce{CO2(g) -> C(s) + O2(g)}\quad \Delta H=+393.5\ \mathrm{kJ/mol}$。两式相加即得目标反应：

    $$\Delta H=-601.7+393.5=-208.2\ \mathrm{kJ/mol}$$

???+ success "例题3"

    氢能是一种理想的绿色能源。已知在 25 ℃和 101 kPa 时：$\ce{H2}$ 的燃烧热为 $-285.8\ \mathrm{kJ/mol}$，$\ce{CH4}$ 的燃烧热为 $-890.3\ \mathrm{kJ/mol}$。若分别取 1 kg $\ce{H2}$ 和 1 kg $\ce{CH4}$ 完全燃烧，试比较两者放出热量的多少，并说明氢能作为能源的优点。

    **答案**：1 kg $\ce{H2}$ 放出约 $1.429\times 10^5\ \mathrm{kJ}$；1 kg $\ce{CH4}$ 放出约 $5.56\times 10^4\ \mathrm{kJ}$。相同质量时氢气放热约为甲烷的 $2.6$ 倍。

    **解析**：

    $$n(\ce{H2})=\frac{1000\ \mathrm{g}}{2\ \mathrm{g\cdot mol^{-1}}}=500\ \mathrm{mol},\quad Q=500\times 285.8=1.429\times 10^5\ \mathrm{kJ}$$

    $$n(\ce{CH4})=\frac{1000\ \mathrm{g}}{16\ \mathrm{g\cdot mol^{-1}}}=62.5\ \mathrm{mol},\quad Q=62.5\times 890.3=5.56\times 10^4\ \mathrm{kJ}$$

    可见相同质量的 $\ce{H2}$ 放出的热量远多于 $\ce{CH4}$，且燃烧产物只有水，对环境无污染，因此氢能是一种理想的绿色能源。

---

## 能力提升

### 易错点分析

!!! warning "常见错误"

    1. **忽略体系与环境的区分**：反应热是体系与环境之间交换的热量，不是"反应物放出的热量"，也不是"生成物吸收的热量"。

    2. **$\Delta H$ 与化学方程式不匹配**：方程式系数扩大或缩小后，$\Delta H$ 必须同步变化。例如把 $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-285.8\ \mathrm{kJ/mol}$ 写成 $\ce{2H2(g) + O2(g) -> 2H2O(l)}$ 时，$\Delta H$ 应为 $-571.6\ \mathrm{kJ/mol}$。

    3. **"mol⁻¹"理解错误**：$\Delta H$ 单位中的 $\mathrm{mol^{-1}}$ 指"每摩尔反应"，既不是"每摩尔某物质"，也不是"每克物质"。

    4. **漏写聚集状态**：$\ce{H2O(l)}$ 与 $\ce{H2O(g)}$ 的燃烧热不同（$-285.8$ 与 $-241.8\ \mathrm{kJ/mol}$），不写状态无法比较。

    5. **符号与"热量"混淆**：$\Delta H$ 为负值表示放热，但回答"放出多少热量"时应取**绝对值**；同时"热量"是过程量，不能写成"反应热是 $-285.8\ \mathrm{kJ}$"以外的错误搭配。

### 知识拓展

#### 1. 键能法估算反应热

利用平均键能可以估算反应热：

$$\Delta H\approx \sum E(\text{反应物断键})-\sum E(\text{生成物成键})$$

用此方法算出的结果通常与实验值接近（教材中 $\ce{H2 + Cl2 -> 2HCl}$ 的计算值为 $-183\ \mathrm{kJ/mol}$，实验值为 $-184.6\ \mathrm{kJ/mol}$），体现了"一般用实验数据表示反应热"。

#### 2. 焓变与键能变化的关系

- 若 $\sum E(\text{断键})>\sum E(\text{成键})$，则 $\Delta H<0$，反应放热；
- 若 $\sum E(\text{断键})<\sum E(\text{成键})$，则 $\Delta H>0$，反应吸热。

因此，通过比较反应物与生成物中化学键的强弱，可以定性判断反应是放热还是吸热。

#### 3. 焓变与燃烧热的关系

- 燃烧热的数值就是**生成指定产物**时反应焓变的负值；
- 对同一种可燃物，生成 $\ce{H2O(l)}$ 的燃烧热绝对值大于生成 $\ce{H2O(g)}$ 的燃烧热绝对值；
- 燃烧热可以比较不同燃料的发热能力，是评价燃料品质的重要依据。

---

## 自我检测

1. 下列反应中，属于吸热反应的是（　）
   - A. $\ce{H2 + Cl2 -> 2HCl}$　B. $\ce{C + O2 -> CO2}$　C. $\ce{CaCO3 ->[高温] CaO + CO2 ^}$　D. $\ce{CH4 + 2O2 -> CO2 + 2H2O}$

2. 在 25 ℃、101 kPa 下，$\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-285.8\ \mathrm{kJ/mol}$，则 $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(g)}$ 的 $\Delta H$ 是（　）
   - A. $-285.8\ \mathrm{kJ/mol}$　B. $+285.8\ \mathrm{kJ/mol}$　C. $-241.8\ \mathrm{kJ/mol}$　D. 不能确定

3. 下列热化学方程式中，$\Delta H$ 与化学计量数对应正确的是（　）
   - A. $\ce{2H2(g) + O2(g) -> 2H2O(l)}\quad \Delta H=-285.8\ \mathrm{kJ/mol}$
   - B. $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-285.8\ \mathrm{kJ/mol}$
   - C. $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-571.6\ \mathrm{kJ/mol}$
   - D. $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}\quad \Delta H=-142.9\ \mathrm{kJ/mol}$

4. 关于燃烧热，下列说法正确的是（　）
   - A. 1 g $\ce{CH4}$ 完全燃烧放出的热量就是 $\ce{CH4}$ 的燃烧热
   - B. 燃烧热必须是 1 mol 纯物质完全燃烧生成指定产物时放出的热量
   - C. 燃烧热的单位是 $\mathrm{kJ}$
   - D. 燃烧热与物质的状态无关

5. 已知：① $\ce{C(s) + O2(g) -> CO2(g)}\quad \Delta H_1=-393.5\ \mathrm{kJ/mol}$；② $\ce{CO(g) + \frac{1}{2}O2(g) -> CO2(g)}\quad \Delta H_2=-283.0\ \mathrm{kJ/mol}$。则 $\ce{C(s) + \frac{1}{2}O2(g) -> CO(g)}$ 的 $\Delta H$ 为（　）
   - A. $-110.5\ \mathrm{kJ/mol}$　B. $+110.5\ \mathrm{kJ/mol}$　C. $-676.5\ \mathrm{kJ/mol}$　D. $-70.5\ \mathrm{kJ/mol}$

6. 强酸强碱稀溶液中和生成 1 mol $\ce{H2O}$ 时放出 57.3 kJ 热量。现有 50 mL 0.50 mol/L 盐酸与 50 mL 0.55 mol/L NaOH 溶液反应（忽略量热计吸热），则体系温度升高约（　）
   - A. 0.2 ℃　B. 3.4 ℃　C. 6.8 ℃　D. 13.7 ℃

7. 1 mol $\ce{CH4}$ 完全燃烧生成 $\ce{CO2(g)}$ 和 $\ce{H2O(l)}$ 时放出 890.3 kJ 热量，则下列热化学方程式正确的是（　）
   - A. $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}\quad \Delta H=-890.3\ \mathrm{kJ/mol}$
   - B. $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(g)}\quad \Delta H=-890.3\ \mathrm{kJ/mol}$
   - C. $\ce{\frac{1}{2}CH4(g) + O2(g) -> \frac{1}{2}CO2(g) + H2O(l)}\quad \Delta H=-890.3\ \mathrm{kJ/mol}$
   - D. $\ce{CH4(g) + 2O2(g) -> CO2(g) + 2H2O(l)}\quad \Delta H=+890.3\ \mathrm{kJ/mol}$

8. 已知 $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(g)}\quad \Delta H=-241.8\ \mathrm{kJ/mol}$，$\ce{H2O(g) -> H2O(l)}\quad \Delta H=-44.0\ \mathrm{kJ/mol}$，则 $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(l)}$ 的 $\Delta H$ 为（　）
   - A. $-197.8\ \mathrm{kJ/mol}$　B. $-285.8\ \mathrm{kJ/mol}$　C. $+285.8\ \mathrm{kJ/mol}$　D. $-239.0\ \mathrm{kJ/mol}$

9. 下列说法正确的是（　）
   - A. 化学反应的 $\Delta H<0$，说明反应需要加热
   - B. 加热促进反应进行，因此加热一定能提高最终产率
   - C. 化学键断裂时吸收能量，化学键形成时释放能量
   - D. 化学反应中的能量变化只与断键有关，与成键无关

10. 已知：① $\ce{C(s) + O2(g) -> CO2(g)}\quad \Delta H_1=-393.5\ \mathrm{kJ/mol}$；② $\ce{CO(g) + \frac{1}{2}O2(g) -> CO2(g)}\quad \Delta H_2=-283.0\ \mathrm{kJ/mol}$；③ $\ce{H2(g) + \frac{1}{2}O2(g) -> H2O(g)}\quad \Delta H_3=-241.8\ \mathrm{kJ/mol}$。则 $\ce{C(s) + H2O(g) -> CO(g) + H2(g)}$ 的 $\Delta H$ 为（　）
    - A. $-110.5\ \mathrm{kJ/mol}$　B. $+131.3\ \mathrm{kJ/mol}$　C. $-131.3\ \mathrm{kJ/mol}$　D. $-483.3\ \mathrm{kJ/mol}$

**参考答案**：1. C　2. C　3. B　4. B　5. A　6. B　7. A　8. B　9. C　10. B
