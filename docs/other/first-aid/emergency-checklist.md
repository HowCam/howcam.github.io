# 紧急检查单

<div class="av-head">
  <div>
    <div class="av-kicker">EMERGENCY CHECKLIST · READ-DO</div>
    <div class="av-title">现场急救检查单</div>
    <div class="av-sub">发现伤员 → 现场安全 → 判断 → 分诊 → 专项处置 → 交接</div>
  </div>
  <a class="av-sos" href="tel:120">☎ 120</a>
</div>

<div class="av-legend">
  <span><i class="av-dot av-dot--red"></i>记忆项：立即执行，不查单</span>
  <span><i class="av-dot av-dot--amber"></i>注意 / 禁忌</span>
  <span><i class="av-dot av-dot--green"></i>决策门：GO / NO-GO</span>
</div>

!!! warning "使用规则"
    1. **先做记忆项**：无反应无呼吸、严重出血、完全气道梗阻，立即处置，不等待。
    2. **再按阶段执行**：逐项朗读“检查项目”，完成“动作标准”后勾选。
    3. **遇到 STOP**：立即停止当前操作，转入对应分支或拨打 120。
    4. 本单不替代 120 和正规红十字救护员培训，操作以当地最新教材和师资要求为准。

<style>
.av-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  background: #101418;
  color: #f5f5f5;
  border-radius: 12px;
  padding: 1rem 1.1rem;
  border-left: 6px solid #d32f2f;
  margin: 1rem 0 .6rem;
}
.av-kicker {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .68rem;
  letter-spacing: .14em;
  color: #ffb74d;
  font-weight: 700;
}
.av-title {
  font-size: 1.35rem;
  font-weight: 800;
  margin-top: .15rem;
}
.av-sub {
  font-size: .78rem;
  color: #b0bec5;
  margin-top: .2rem;
}
.av-sos {
  flex: none;
  background: #d32f2f;
  color: #fff !important;
  text-decoration: none;
  font-weight: 800;
  padding: .65rem 1rem;
  border-radius: 8px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  letter-spacing: .05em;
}
.av-sos:hover { background: #b71c1c; }
.av-legend {
  display: flex;
  flex-wrap: wrap;
  gap: .6rem 1rem;
  font-size: .75rem;
  color: var(--md-default-fg-color--light);
  margin: .4rem 0 1rem;
}
.av-legend span {
  display: inline-flex;
  align-items: center;
  gap: .35rem;
}
.av-dot {
  width: .55rem;
  height: .55rem;
  border-radius: 50%;
  display: inline-block;
}
.av-dot--red { background: #d32f2f; }
.av-dot--amber { background: #f57c00; }
.av-dot--green { background: #2e7d32; }
.av-table {
  width: 100%;
  border-collapse: collapse;
  margin: .6rem 0 1rem;
  font-size: .84rem;
}
.av-table th {
  background: var(--md-code-bg-color);
  text-align: left;
  font-size: .72rem;
  letter-spacing: .03em;
  padding: .45rem .55rem;
  border: 1px solid var(--md-default-fg-color--lightest);
}
.av-table td {
  padding: .45rem .55rem;
  border: 1px solid var(--md-default-fg-color--lightest);
  vertical-align: top;
  line-height: 1.5;
}
.av-table td:first-child {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 700;
  white-space: nowrap;
  color: var(--md-default-fg-color--light);
}
.av-table td:last-child {
  text-align: center;
  width: 3.2rem;
}
.av-table input[type="checkbox"] {
  width: 1.1rem;
  height: 1.1rem;
  accent-color: #d32f2f;
  cursor: pointer;
}
.av-table tr:has(input:checked) td { opacity: .5; }
.av-table tr:has(input:checked) td:last-child { opacity: 1; }
.av-table a {
  text-decoration: none;
  font-weight: 600;
}
.av-memory {
  border: 1px solid rgba(211, 47, 47, .45);
  border-left: 6px solid #d32f2f;
  background: rgba(211, 47, 47, .07);
  border-radius: 10px;
  padding: .7rem .9rem;
  margin: .8rem 0;
}
.av-memory-title {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .72rem;
  font-weight: 800;
  letter-spacing: .08em;
  color: #d32f2f;
  margin-bottom: .35rem;
}
.av-memory ul {
  margin: 0;
  padding-left: 1.1rem;
}
.av-memory li {
  margin: .25rem 0;
  font-size: .84rem;
}
.av-gate {
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 10px;
  padding: .7rem .9rem;
  margin: .8rem 0;
  background: var(--md-code-bg-color);
}
.av-gate-title {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .72rem;
  font-weight: 800;
  letter-spacing: .08em;
  margin-bottom: .35rem;
}
.av-gate-row {
  font-size: .84rem;
  margin: .2rem 0;
}
.av-go,
.av-stop {
  display: inline-block;
  color: #fff;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 800;
  font-size: .7rem;
  padding: .1rem .4rem;
  border-radius: 4px;
  margin-right: .3rem;
}
.av-go { background: #2e7d32; }
.av-stop { background: #d32f2f; }
.av-caution {
  border-left: 6px solid #f57c00;
  background: rgba(245, 124, 0, .08);
  border-radius: 8px;
  padding: .6rem .85rem;
  margin: .7rem 0;
  font-size: .83rem;
}
.av-caution b { color: #e65100; }
.av-back {
  display: inline-block;
  margin: .1rem 0 .8rem;
  font-size: .78rem;
  font-weight: 700;
  text-decoration: none;
}
.av-back:hover { text-decoration: underline; }
h2[id] { scroll-margin-top: 5rem; }
h2:target { animation: av-target 1.6s ease; }
@keyframes av-target {
  0%, 100% { background: transparent; }
  25% { background: rgba(245, 124, 0, .2); }
}
@media (max-width: 600px) {
  .av-head { flex-direction: column; align-items: flex-start; }
  .av-table { font-size: .78rem; }
  .av-table th, .av-table td { padding: .35rem .4rem; }
}
@media print {
  .av-sos, .av-back { display: none; }
  .av-head { background: #fff; color: #000; border: 2px solid #000; }
  .av-memory, .av-table, .av-gate, .av-caution { break-inside: avoid; }
}
</style>

## PHASE 0 · 现场安全 / SCENE {#scene}

**触发条件**：发现伤员，准备接近。

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>0.1</td><td>现场安全？</td><td>360°观察：车辆、火源、电线、坍塌、毒气、漏电。</td><td><input type="checkbox"></td></tr>
    <tr><td>0.2</td><td>自身防护？</td><td>戴手套、口罩；无手套可用干净塑料袋代替。</td><td><input type="checkbox"></td></tr>
    <tr><td>0.3</td><td>撤离判断？</td><td>现场不安全 → 撤离至安全区，呼救；<strong>禁止进入</strong>。现场安全 → 继续。</td><td><input type="checkbox"></td></tr>
    <tr><td>0.4</td><td>呼救分工？</td><td>指定 1 人拨打 120；指定 1 人取 AED。独自一人时先拨 120 开免提，再施救。</td><td><input type="checkbox"></td></tr>
    <tr><td>0.5</td><td>接近路线？</td><td>从伤员侧方接近，避免站在车辆通行方向。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">决策门 · GO / NO-GO</div>
  <div class="av-gate-row"><span class="av-go">GO</span>现场安全 → 进入 PHASE 1。</div>
  <div class="av-gate-row"><span class="av-stop">NO-GO</span>现场不安全 → 撤离、呼救、报警；等待专业救援。</div>
</div>

## PHASE 1 · 判断 / ASSESS {#assess}

**触发条件**：现场安全，已接近伤员。

<div class="av-memory">
  <div class="av-memory-title">MEMORY ITEMS · 先做，不查单</div>
  <ul>
    <li><strong>无反应 + 无正常呼吸（或仅濒死叹息）</strong> → 立即胸外按压。</li>
    <li><strong>严重外出血</strong> → 立即直接压迫。</li>
    <li><strong>完全气道梗阻</strong> → 立即海姆立克 / 胸部冲击。</li>
  </ul>
</div>

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>1.1</td><td>有反应？</td><td>轻拍双肩，俯身高声呼唤；无应答 = 无反应。</td><td><input type="checkbox"></td></tr>
    <tr><td>1.2</td><td>有正常呼吸？</td><td>看、听、感觉约 10 秒；无呼吸或仅濒死叹息 = 异常。</td><td><input type="checkbox"></td></tr>
    <tr><td>1.3</td><td>分诊？</td><td>按 PHASE 2 选择对应检查单。</td><td><input type="checkbox"></td></tr>
    <tr><td>1.4</td><td>记录时间？</td><td>记录发现时间、发病时间。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">判断结果 → 转入</div>
  <div class="av-gate-row"><span class="av-stop">3A</span>无反应 + 无呼吸/仅叹息 → <a href="#cpr">心肺复苏 + AED</a></div>
  <div class="av-gate-row"><span class="av-stop">3B</span>有反应 + 呼吸困难/抓喉/发绀 → <a href="#airway">气道梗阻</a></div>
  <div class="av-gate-row"><span class="av-stop">3C</span>有反应 + 严重外出血 → <a href="#bleeding">严重出血</a></div>
  <div class="av-gate-row"><span class="av-go">2</span>有反应 + 呼吸正常 → <a href="#triage">分诊</a></div>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 2 · 分诊 / TRIAGE {#triage}

<table class="av-table">
  <thead>
    <tr><th>发现</th><th>立即转入</th></tr>
  </thead>
  <tbody>
    <tr><td>无反应、无呼吸 / 仅濒死叹息</td><td><a href="#cpr">3A 心肺复苏 + AED</a></td></tr>
    <tr><td>不能说话、抓喉、面色发绀</td><td><a href="#airway">3B 气道梗阻</a></td></tr>
    <tr><td>喷射状出血 / 大量外出血</td><td><a href="#bleeding">3C 严重出血</a></td></tr>
    <tr><td>胸痛、胸闷、大汗、放射痛</td><td><a href="#chest">3D 胸痛 / 疑似心梗</a></td></tr>
    <tr><td>口角歪斜、肢体无力、言语不清</td><td><a href="#stroke">3E 疑似卒中</a></td></tr>
    <tr><td>抽搐、昏迷、晕厥、低血糖</td><td><a href="#seizure">3F 意识障碍</a></td></tr>
    <tr><td>中暑、溺水、触电</td><td><a href="#environment">3G 环境急症</a></td></tr>
    <tr><td>伤口、骨折、烧烫伤、扭伤</td><td><a href="#trauma">3H 创伤救护</a></td></tr>
    <tr><td>其他 / 不确定</td><td><a href="#call">拨打 120 + 持续观察</a></td></tr>
  </tbody>
</table>

## PHASE 3A · 心肺复苏 / CPR + AED {#cpr}

<div class="av-memory">
  <div class="av-memory-title">MEMORY ITEM · 立即执行</div>
  <p><strong>无反应 + 无正常呼吸（或仅濒死叹息）→ 立即胸外按压，不等待。</strong></p>
</div>

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3A.1</td><td>呼救？</td><td>指定 120 / AED；表明“我是红十字救护员”。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.2</td><td>体位？</td><td>仰卧硬平面，解开上衣。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.3</td><td>按压？</td><td>两乳头连线中点；掌根；深度 5～6 cm；频率 100～120 次/分；充分回弹。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.4</td><td>通气？</td><td>30:2；仰头举颏；吹气约 1 秒，见胸廓起伏。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.5</td><td>循环？</td><td>5 组 ≈ 2 分钟；中断 &lt; 10 秒；每 2 分钟换人。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.6</td><td>AED？</td><td>开机 → 贴片（右上胸壁锁骨下 + 左乳头外侧腋前线）→ 分析时离开 → 电击 → 立即 CPR 2 分钟。</td><td><input type="checkbox"></td></tr>
    <tr><td>3A.7</td><td>终止？</td><td>恢复呼吸 / 急救人员接手 / AED 提示停止。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<table class="av-table">
  <thead>
    <tr><th>项目</th><th>成人</th><th>儿童（1 岁至青春期）</th><th>婴儿（&lt; 1 岁）</th></tr>
  </thead>
  <tbody>
    <tr><td>按压深度</td><td>5～6 cm</td><td>约 5 cm（≥ 1/3 胸廓前后径）</td><td>约 4 cm（≥ 1/3 胸廓前后径）</td></tr>
    <tr><td>按压手法</td><td>双手掌根</td><td>单手或双手掌根</td><td>两指 / 双拇指环抱</td></tr>
    <tr><td>按压通气比</td><td>30:2</td><td>单人 30:2；双人 15:2</td><td>单人 30:2；双人 15:2</td></tr>
    <tr><td>人工呼吸</td><td>口对口</td><td>口对口</td><td>口对口鼻</td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不掐人中、不喂水、不等待。</li>
    <li>AED 分析心律和电击时，所有人不得接触伤员。</li>
    <li>不因害怕做错而不敢按压；不按压才是最坏的选择。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3B · 气道梗阻 / AIRWAY {#airway}

<div class="av-gate">
  <div class="av-gate-title">判断门 · 能咳嗽 / 能说话？</div>
  <div class="av-gate-row"><span class="av-go">轻度</span>能咳嗽、能说话 → 鼓励咳嗽，密切观察；不强行干预。</div>
  <div class="av-gate-row"><span class="av-stop">重度</span>不能咳嗽、不能说话、面色发绀 → 立即 120 + 腹部冲击。</div>
  <div class="av-gate-row"><span class="av-stop">无意识</span>立即心肺复苏；每次开放气道检查异物。</div>
</div>

<table class="av-table">
  <thead>
    <tr><th>#</th><th>对象</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3B.1</td><td>成人</td><td>站在身后，一手握拳，拳眼置于肚脐上方、剑突下方；另一手包住拳头，快速向内向上冲击腹部。</td><td><input type="checkbox"></td></tr>
    <tr><td>3B.2</td><td>孕妇 / 肥胖者</td><td>改为胸部冲击：双手在胸骨下半部快速向内冲击。</td><td><input type="checkbox"></td></tr>
    <tr><td>3B.3</td><td>婴儿</td><td>俯卧头低脚高，两肩胛骨之间拍击 5 次；翻转仰卧，两乳头连线中点下方按压 5 次；交替进行。</td><td><input type="checkbox"></td></tr>
    <tr><td>3B.4</td><td>无意识</td><td>放平，立即 CPR；每次开放气道时检查口腔。</td><td><input type="checkbox"></td></tr>
    <tr><td>3B.5</td><td>独自一人</td><td>用自己的拳头冲击腹部，或借助椅背、桌边缘压迫上腹部。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不盲目用手指掏挖看不见的异物。</li>
    <li>不倒挂控水、不剧烈拍背。</li>
    <li>不给还能说话的伤员强行灌水、塞食物。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3C · 严重出血 / BLEEDING {#bleeding}

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3C.1</td><td>防护？</td><td>戴手套，避免直接接触血液。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.2</td><td>直接压迫？</td><td>用无菌敷料或干净布料直接压在伤口上，持续约 10 分钟。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.3</td><td>加压包扎？</td><td>出血未止，在敷料外加压包扎；不频繁揭开查看。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.4</td><td>止血带？</td><td>仅四肢大动脉出血且其他方法无效时使用；加衬垫；记录时间；每 40～50 分钟放松 2～3 分钟；放松时改直接压迫。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.5</td><td>查血运？</td><td>露出指（趾）端，查颜色、温度、感觉、运动。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.6</td><td>抗休克？</td><td>平卧、保暖；无禁忌时抬高下肢 20～30 度。</td><td><input type="checkbox"></td></tr>
    <tr><td>3C.7</td><td>异物？</td><td>插入伤口的异物不拔出，周围固定后送医。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">STOP / 立即拨打 120</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>喷射状出血，或敷料迅速被血液浸透。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>使用止血带仍不能有效止血。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>面色苍白、四肢湿冷、脉搏细速、意识模糊。</div>
</div>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不在伤口上撒药粉、香灰、泥土。</li>
    <li>不用细绳、铁丝代替止血带。</li>
    <li>不随意拔出插入伤口的异物。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3D · 胸痛 / 疑似心肌梗死 {#chest}

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3D.1</td><td>停止活动？</td><td>安静休息，取半坐位或舒适体位。</td><td><input type="checkbox"></td></tr>
    <tr><td>3D.2</td><td>呼救？</td><td>立即拨打 120；不自行驾车送医。</td><td><input type="checkbox"></td></tr>
    <tr><td>3D.3</td><td>松解？</td><td>解开衣领、腰带，保持空气流通。</td><td><input type="checkbox"></td></tr>
    <tr><td>3D.4</td><td>用药？</td><td>仅有医嘱且随身携带硝酸甘油时，协助舌下含服；否则不给药。</td><td><input type="checkbox"></td></tr>
    <tr><td>3D.5</td><td>监测？</td><td>观察意识、呼吸；发生心搏骤停立即 CPR。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">STOP / 立即拨打 120</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>胸痛持续超过 15 分钟，休息或含服硝酸甘油不缓解。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>伴大汗、恶心、濒死感，或疼痛放射至左肩、左臂、下颌。</div>
</div>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不让伤员步行、爬楼或自行驾车。</li>
    <li>不随意搬动、不喂水喂食。</li>
    <li>不给没有医嘱的人乱服硝酸甘油或其他药物。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3E · 疑似脑卒中 / FAST {#stroke}

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3E.1</td><td><strong>F</strong> · Face</td><td>让伤员微笑，观察口角是否歪斜、面部是否不对称。</td><td><input type="checkbox"></td></tr>
    <tr><td>3E.2</td><td><strong>A</strong> · Arms</td><td>让伤员双臂平举，观察一侧是否无力下垂。</td><td><input type="checkbox"></td></tr>
    <tr><td>3E.3</td><td><strong>S</strong> · Speech</td><td>让伤员说一句完整的话，观察是否含糊不清或不能理解。</td><td><input type="checkbox"></td></tr>
    <tr><td>3E.4</td><td><strong>T</strong> · Time</td><td>记录最后正常时间，立即拨打 120。</td><td><input type="checkbox"></td></tr>
    <tr><td>3E.5</td><td>体位？</td><td>平卧，头偏向一侧，清除口鼻异物或假牙。</td><td><input type="checkbox"></td></tr>
    <tr><td>3E.6</td><td>禁食？</td><td>不喂水、不喂食、不自行喂药。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不掐人中、不扎手指放血、不拍打胳膊。</li>
    <li>不喂安宫牛黄丸等药物。</li>
    <li>不因症状暂时缓解就取消 120。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3F · 抽搐 / 昏迷 / 晕厥 / 低血糖 {#seizure}

### 3F-1 · 抽搐（癫痫发作）

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3F.1</td><td>保护？</td><td>移开周围危险物品，头下垫软物，保护头部。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.2</td><td>气道？</td><td>解开衣领；抽搐停止后转为侧卧位。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.3</td><td>计时？</td><td>记录发作开始时间，观察持续多久。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.4</td><td>呼救？</td><td>发作超过 5 分钟、反复发作或受伤 → 立即 120。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不强行按压肢体，不往口中塞筷子、毛巾或手指。</li>
    <li>不掐人中，不喂水喂药。</li>
    <li>不在抽搐时强行搬动，除非现场有危险。</li>
  </ul>
</div>

### 3F-2 · 昏迷

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3F.5</td><td>呼吸？</td><td>检查意识和呼吸；无呼吸立即 CPR。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.6</td><td>体位？</td><td>有呼吸时取稳定侧卧位，保持气道通畅。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.7</td><td>清理？</td><td>清除口鼻异物，取下假牙。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.8</td><td>呼救？</td><td>拨打 120，密切观察呼吸和面色。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不喂水、不喂食、不喂药。</li>
    <li>不让昏迷者仰卧不管，防止舌根后坠和误吸。</li>
  </ul>
</div>

### 3F-3 · 晕厥

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3F.9</td><td>体位？</td><td>平卧，抬高下肢 20～30 度。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.10</td><td>松解？</td><td>松解衣领、腰带，保持通风。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.11</td><td>起身？</td><td>清醒后不要立即站立，先坐一会儿再慢慢起身。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.12</td><td>呼救？</td><td>超过 1～2 分钟不醒、反复晕厥或伴胸痛、心悸 → 120。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

### 3F-4 · 低血糖

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3F.13</td><td>清醒？</td><td>能吞咽时，立即给含糖食物或饮料（糖水、果汁、糖果）。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.14</td><td>复测？</td><td>15 分钟后症状不缓解，可再次给糖，并拨打 120。</td><td><input type="checkbox"></td></tr>
    <tr><td>3F.15</td><td>昏迷？</td><td>不喂食，保持气道通畅，立即送医。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3G · 中暑 / 溺水 / 触电 {#environment}

### 3G-1 · 中暑

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3G.1</td><td>转移？</td><td>迅速移到阴凉通风处，解开或脱去衣物。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.2</td><td>降温？</td><td>湿毛巾擦拭、扇风；冰袋敷颈部、腋下、腹股沟。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.3</td><td>补液？</td><td>意识清醒者少量多次补充淡盐水或含电解质饮料。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.4</td><td>呼救？</td><td>高热、无汗、昏迷、抽搐 → 立即 120，边降温边送医。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不给昏迷者喂水。</li>
    <li>不大量饮用冰水，不用酒精擦拭全身。</li>
  </ul>
</div>

### 3G-2 · 溺水

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3G.5</td><td>自身安全？</td><td>优先用救生圈、竹竿、绳索间接救援，不盲目下水。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.6</td><td>清理？</td><td>上岸后检查意识和呼吸，清理口鼻泥沙、水草。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.7</td><td>CPR？</td><td>无呼吸或仅濒死叹息 → 立即 CPR，尽快给予人工呼吸。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.8</td><td>呼救？</td><td>拨打 120，注意保暖。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不倒挂控水或长时间控水，以免延误抢救。</li>
    <li>不因为溺水者“还有气”就忽略后续观察。</li>
  </ul>
</div>

### 3G-3 · 触电

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3G.9</td><td>断电？</td><td>先切断电源，或用干燥木棍、塑料等绝缘物挑开电线。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.10</td><td>接触？</td><td>确认安全后再接触伤员，不直接用手拉。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.11</td><td>CPR？</td><td>检查意识和呼吸；心搏骤停立即 CPR。</td><td><input type="checkbox"></td></tr>
    <tr><td>3G.12</td><td>送医？</td><td>处理电烧伤，覆盖干净敷料，拨打 120。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不在潮湿地面贸然施救。</li>
    <li>不用金属或潮湿物品挑电线。</li>
    <li>不因伤员清醒就拒绝送医，电击可能导致迟发性心律失常。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 3H · 创伤 / 骨折 / 烧烫伤 {#trauma}

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>3H.1</td><td>顺序？</td><td>先止血、包扎，再固定、搬运。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.2</td><td>固定？</td><td>夹板长度超过骨折上下两个关节；加衬垫；松紧适宜。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.3</td><td>血运？</td><td>露出指（趾）端，查颜色、温度、感觉、运动。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.4</td><td>烧烫伤？</td><td>冲、脱、泡、盖、送；冷水冲洗 15～30 分钟。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.5</td><td>断肢？</td><td>干净敷料包裹 → 干燥塑料袋 → 冰水混合物；不直接浸水或冰水。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.6</td><td>异物 / 内脏？</td><td>异物不拔出，固定后送医；内脏脱出不还纳，覆盖保护。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.7</td><td>脊柱？</td><td>保持头颈躯干一条直线；硬板担架多人平托。</td><td><input type="checkbox"></td></tr>
    <tr><td>3H.8</td><td>扭伤？</td><td>制动、冷敷（24～48 小时内）、加压包扎、抬高；不立即热敷或揉搓。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">STOP / 立即拨打 120</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>大出血、开放性骨折、肢体离断。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>大面积烧烫伤，或面部、呼吸道烧伤。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>头部外伤后昏迷、呕吐、瞳孔不等大。</div>
  <div class="av-gate-row"><span class="av-stop">STOP</span>怀疑脊柱、骨盆、胸部或腹部严重损伤。</div>
</div>

<div class="av-caution">
  <b>CAUTION / 禁忌</b>
  <ul>
    <li>不强行复位骨折，不回纳外露的骨折端。</li>
    <li>不在烧烫伤伤口上涂牙膏、酱油、香油。</li>
    <li>不挑破水疱，不将断肢直接泡在水或冰水中。</li>
    <li>不一人抱头一人抱脚搬运疑似脊柱损伤者。</li>
  </ul>
</div>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

## PHASE 4 · 交接 / HANDOVER {#handover}

<table class="av-table">
  <thead>
    <tr><th>#</th><th>交接项目（Challenge）</th><th>内容（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>4.1</td><td>时间？</td><td>受伤时间、发病时间、发现时间。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.2</td><td>意识？</td><td>意识、呼吸、脉搏、面色变化。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.3</td><td>伤情？</td><td>出血部位、伤口情况、骨折部位。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.4</td><td>处置？</td><td>CPR 开始时间、AED 电击次数、止血带绑扎时间。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.5</td><td>病史？</td><td>姓名、年龄、过敏史、既往病史、用药情况（如知道）。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.6</td><td>现场？</td><td>是否还有其他伤员或危险因素。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<div class="av-gate">
  <div class="av-gate-title">结束检查 · FINAL GATE</div>
  <div class="av-gate-row"><span class="av-go">GO</span>已交接给急救人员 → 记录、整理、离开。</div>
  <div class="av-gate-row"><span class="av-stop">HOLD</span>伤员情况恶化 → 返回 PHASE 1 重新判断。</div>
</div>

## 附录 · 120 话术 {#call}

<table class="av-table">
  <thead>
    <tr><th>顺序</th><th>内容</th><th>示例</th></tr>
  </thead>
  <tbody>
    <tr><td>1</td><td>地点</td><td>“我在××路××号××小区×号楼×单元××室，附近有××标志物。”</td></tr>
    <tr><td>2</td><td>伤情</td><td>“有人晕倒 / 车祸 / 出血 / 胸痛；现在无意识、无呼吸 / 有呼吸但不能说话。”</td></tr>
    <tr><td>3</td><td>人数</td><td>“现场共有×名伤员，其中×人伤情较重。”</td></tr>
    <tr><td>4</td><td>已采取措施</td><td>“我正在做心肺复苏 / 止血 / 包扎。”</td></tr>
    <tr><td>5</td><td>联系方式</td><td>“我的电话是×××，请保持联系。”</td></tr>
  </tbody>
</table>

<table class="av-table">
  <thead>
    <tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr>
  </thead>
  <tbody>
    <tr><td>5.1</td><td>说清楚？</td><td>确认调度员听清地址和伤情后，再挂断电话。</td><td><input type="checkbox"></td></tr>
    <tr><td>5.2</td><td>接应？</td><td>派人到路口或小区门口接应救护车。</td><td><input type="checkbox"></td></tr>
    <tr><td>5.3</td><td>畅通？</td><td>保持电话畅通，按调度员指导操作。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

<p><a class="av-back" href="#triage">↑ 返回分诊</a></p>

!!! tip "最后提醒"
    急救的核心顺序是：**先呼救、再施救、不帮倒忙**。本检查单可打印备用，但请务必参加正规红十字救护员培训，在模型上练习心肺复苏、AED、止血包扎和骨折固定。
