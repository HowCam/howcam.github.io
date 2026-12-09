# 紧急检查单

!!! warning "使用规则"
    - 这是一个**点选式向导**：点最符合的按钮，页面会自动跳到下一步。
    - 先做红色**记忆项**，再按表格逐项勾选。
    - 现场不安全，先撤离、呼救，不要进入。
    - 本单不替代 120 和正规红十字救护员培训。

<div class="wiz" id="ec-wiz">
  <div class="wiz-bar">
    <div>
      <span class="wiz-kicker">EMERGENCY CHECKLIST · READ-DO</span>
      <span class="wiz-bar-title">现场急救 · 逐步判断</span>
    </div>
    <a class="wiz-sos" href="tel:120">☎ 120</a>
  </div>

  <div class="wiz-status">
    <span class="wiz-progress" data-wiz-progress>STEP 1</span>
    <span class="wiz-trail" data-wiz-trail>按提示点选，页面自动跳到下一步</span>
    <button class="wiz-restart" type="button" data-restart>↺ 重新开始</button>
  </div>

  <p class="wiz-fallback">当前脚本未启用：以下为完整检查单，请按顺序阅读；点击选项也会跳到对应章节。</p>

  <div class="wiz-legend">
    <span><i class="wiz-dot wiz-dot--red"></i>记忆项：立即执行</span>
    <span><i class="wiz-dot wiz-dot--amber"></i>注意 / 禁忌</span>
    <span><i class="wiz-dot wiz-dot--green"></i>决策门：GO / NO-GO</span>
  </div>

  <section class="wiz-step" id="start" data-step="start" data-title="现场安全">
    <div class="wiz-q">
      <span class="wiz-q-no">Q1</span>
      <h3>现场安全吗？</h3>
    </div>
    <p class="wiz-hint">先看周围：车辆、火源、电线、坍塌、毒气、漏电。<strong>不确定就选“不安全”。</strong></p>
    <div class="wiz-opts">
      <a class="wiz-opt wiz-opt--go" href="#assess" data-next="assess">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">现场安全</span></span>
        <span class="wiz-opt-sub">可以靠近伤员</span>
        <span class="wiz-opt-go">跳到下一步 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#unsafe" data-next="unsafe">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">现场不安全 / 不确定</span></span>
        <span class="wiz-opt-sub">有危险，或无法确认安全</span>
        <span class="wiz-opt-go">查看处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="unsafe" data-step="unsafe" data-title="现场不安全" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">NO-GO</span>
      <h3>现场不安全：先撤离，不要进入</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEMS · 立即执行</span>
      <ul>
        <li>撤离到安全区域，<strong>禁止进入危险区</strong>。</li>
        <li>大声呼救，拨打 <strong>119 / 120</strong>。</li>
      </ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>0.1</td><td>撤离？</td><td>远离车辆、火源、电线、坍塌、毒气、漏电区域。</td><td><input type="checkbox"></td></tr>
        <tr><td>0.2</td><td>呼救？</td><td>指定 1 人拨 119 和 120，说明地点和现场危险。</td><td><input type="checkbox"></td></tr>
        <tr><td>0.3</td><td>警戒？</td><td>阻止其他人进入危险区，等待专业救援。</td><td><input type="checkbox"></td></tr>
        <tr><td>0.4</td><td>报告？</td><td>在安全区向救援人员说明伤员位置和危险源。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不进入危险区，不成为第二个伤员。</li>
        <li>不在未断电时接触触电者。</li>
        <li>不在火场、毒气、坍塌区域盲目搬动伤员。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#start" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step" id="assess" data-step="assess" data-title="有反应吗">
    <div class="wiz-q">
      <span class="wiz-q-no">Q2</span>
      <h3>伤员有反应吗？</h3>
    </div>
    <p class="wiz-hint">轻拍双肩，俯身高声呼唤：“你怎么了？”</p>
    <div class="wiz-opts">
      <a class="wiz-opt wiz-opt--go" href="#breathe" data-next="breathe">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">有反应</span></span>
        <span class="wiz-opt-sub">能应答、能说话、能眨眼</span>
        <span class="wiz-opt-go">继续判断 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#breathe2" data-next="breathe2">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">无反应</span></span>
        <span class="wiz-opt-sub">呼叫、拍肩均无回应</span>
        <span class="wiz-opt-go">继续判断 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#seizure" data-next="seizure">
        <span class="wiz-opt-head"><span class="wiz-opt-key">C</span><span class="wiz-opt-main">正在抽搐</span></span>
        <span class="wiz-opt-sub">四肢抽动、意识丧失</span>
        <span class="wiz-opt-go">查看抽搐处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step" id="breathe" data-step="breathe" data-title="呼吸正常吗">
    <div class="wiz-q">
      <span class="wiz-q-no">Q3</span>
      <h3>呼吸正常吗？</h3>
    </div>
    <p class="wiz-hint">看胸廓起伏约 10 秒。有反应的人，重点看能不能说话、有没有抓喉。</p>
    <div class="wiz-opts">
      <a class="wiz-opt wiz-opt--go" href="#triage" data-next="triage">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">呼吸正常</span></span>
        <span class="wiz-opt-sub">能正常说话、咳嗽、呼吸</span>
        <span class="wiz-opt-go">进入分诊 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#airway" data-next="airway">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">不能说话 / 抓喉 / 发绀</span></span>
        <span class="wiz-opt-sub">怀疑气道异物梗阻</span>
        <span class="wiz-opt-go">查看气道处置 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#dyspnea" data-next="dyspnea">
        <span class="wiz-opt-head"><span class="wiz-opt-key">C</span><span class="wiz-opt-main">其他呼吸困难</span></span>
        <span class="wiz-opt-sub">喘憋、气促、说话断续</span>
        <span class="wiz-opt-go">查看呼吸困难处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step" id="breathe2" data-step="breathe2" data-title="无反应·呼吸">
    <div class="wiz-q">
      <span class="wiz-q-no">Q4</span>
      <h3>无反应：有正常呼吸吗？</h3>
    </div>
    <p class="wiz-hint">看、听、感觉约 10 秒。<strong>无呼吸或仅有濒死叹息 = 心搏骤停。</strong></p>
    <div class="wiz-opts">
      <a class="wiz-opt wiz-opt--stop" href="#cpr" data-next="cpr">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">无呼吸 / 仅濒死叹息</span></span>
        <span class="wiz-opt-sub">立即心肺复苏，不要等待</span>
        <span class="wiz-opt-go">跳到 CPR + AED →</span>
      </a>
      <a class="wiz-opt wiz-opt--go" href="#coma" data-next="coma">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">有正常呼吸</span></span>
        <span class="wiz-opt-sub">胸廓有起伏，呼吸平稳</span>
        <span class="wiz-opt-go">查看昏迷处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step" id="triage" data-step="triage" data-title="分诊">
    <div class="wiz-q">
      <span class="wiz-q-no">Q5</span>
      <h3>最危险、最符合的是哪一项？</h3>
    </div>
    <p class="wiz-hint">按顺序选一项。拿不准就选最后一项“其他 / 不确定”。</p>
    <div class="wiz-opts">
      <a class="wiz-opt wiz-opt--stop" href="#bleeding" data-next="bleeding">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">严重外出血</span></span>
        <span class="wiz-opt-sub">喷射状、大量、敷料迅速浸透</span>
        <span class="wiz-opt-go">查看止血 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#chest" data-next="chest">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">胸痛 / 胸闷 / 大汗</span></span>
        <span class="wiz-opt-sub">压榨性疼痛，可放射至肩、臂、下颌</span>
        <span class="wiz-opt-go">查看胸痛处置 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#stroke" data-next="stroke">
        <span class="wiz-opt-head"><span class="wiz-opt-key">C</span><span class="wiz-opt-main">口角歪斜 / 肢体无力 / 言语不清</span></span>
        <span class="wiz-opt-sub">疑似脑卒中</span>
        <span class="wiz-opt-go">查看 FAST 识别 →</span>
      </a>
      <a class="wiz-opt" href="#env" data-next="env">
        <span class="wiz-opt-head"><span class="wiz-opt-key">D</span><span class="wiz-opt-main">中暑 / 溺水 / 触电</span></span>
        <span class="wiz-opt-sub">环境因素导致的急症</span>
        <span class="wiz-opt-go">选择具体类型 →</span>
      </a>
      <a class="wiz-opt" href="#trauma" data-next="trauma">
        <span class="wiz-opt-head"><span class="wiz-opt-key">E</span><span class="wiz-opt-main">伤口 / 骨折 / 烧烫伤 / 扭伤</span></span>
        <span class="wiz-opt-sub">创伤救护</span>
        <span class="wiz-opt-go">查看创伤处置 →</span>
      </a>
      <a class="wiz-opt" href="#other" data-next="other">
        <span class="wiz-opt-head"><span class="wiz-opt-key">F</span><span class="wiz-opt-main">晕厥 / 低血糖 / 动物咬伤 / 中毒</span></span>
        <span class="wiz-opt-sub">其他常见急症</span>
        <span class="wiz-opt-go">选择具体类型 →</span>
      </a>
      <a class="wiz-opt wiz-opt--go" href="#general" data-next="general">
        <span class="wiz-opt-head"><span class="wiz-opt-key">G</span><span class="wiz-opt-main">其他 / 不确定</span></span>
        <span class="wiz-opt-sub">拨打 120，持续观察</span>
        <span class="wiz-opt-go">查看一般处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step" id="env" data-step="env" data-title="环境急症">
    <div class="wiz-q">
      <span class="wiz-q-no">Q6</span>
      <h3>是哪一种环境急症？</h3>
    </div>
    <p class="wiz-hint">按现场情况选一项。</p>
    <div class="wiz-opts">
      <a class="wiz-opt" href="#heat" data-next="heat">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">中暑</span></span>
        <span class="wiz-opt-sub">高温环境、头晕、高热、无汗</span>
        <span class="wiz-opt-go">查看中暑处置 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#drowning" data-next="drowning">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">溺水</span></span>
        <span class="wiz-opt-sub">从水中救出，呼吸异常</span>
        <span class="wiz-opt-go">查看溺水处置 →</span>
      </a>
      <a class="wiz-opt wiz-opt--stop" href="#electric" data-next="electric">
        <span class="wiz-opt-head"><span class="wiz-opt-key">C</span><span class="wiz-opt-main">触电</span></span>
        <span class="wiz-opt-sub">接触电源、雷击</span>
        <span class="wiz-opt-go">查看触电处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step" id="other" data-step="other" data-title="其他情况">
    <div class="wiz-q">
      <span class="wiz-q-no">Q7</span>
      <h3>是哪一种情况？</h3>
    </div>
    <p class="wiz-hint">拿不准就选“其他 / 不确定”。</p>
    <div class="wiz-opts">
      <a class="wiz-opt" href="#syncope" data-next="syncope">
        <span class="wiz-opt-head"><span class="wiz-opt-key">A</span><span class="wiz-opt-main">晕厥（已清醒）</span></span>
        <span class="wiz-opt-sub">短暂意识丧失，已恢复</span>
        <span class="wiz-opt-go">查看晕厥处置 →</span>
      </a>
      <a class="wiz-opt" href="#hypoglycemia" data-next="hypoglycemia">
        <span class="wiz-opt-head"><span class="wiz-opt-key">B</span><span class="wiz-opt-main">低血糖</span></span>
        <span class="wiz-opt-sub">心慌、出汗、饥饿、手抖</span>
        <span class="wiz-opt-go">查看低血糖处置 →</span>
      </a>
      <a class="wiz-opt" href="#bite" data-next="bite">
        <span class="wiz-opt-head"><span class="wiz-opt-key">C</span><span class="wiz-opt-main">动物咬伤 / 抓伤</span></span>
        <span class="wiz-opt-sub">猫、狗、蝙蝠等</span>
        <span class="wiz-opt-go">查看咬伤处置 →</span>
      </a>
      <a class="wiz-opt" href="#poison" data-next="poison">
        <span class="wiz-opt-head"><span class="wiz-opt-key">D</span><span class="wiz-opt-main">中毒</span></span>
        <span class="wiz-opt-sub">吸入、皮肤接触、食入</span>
        <span class="wiz-opt-go">查看中毒处置 →</span>
      </a>
      <a class="wiz-opt wiz-opt--go" href="#general" data-next="general">
        <span class="wiz-opt-head"><span class="wiz-opt-key">E</span><span class="wiz-opt-main">其他 / 不确定</span></span>
        <span class="wiz-opt-sub">拨打 120，持续观察</span>
        <span class="wiz-opt-go">查看一般处置 →</span>
      </a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="cpr" data-step="cpr" data-title="心肺复苏" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">MEMORY ITEM</span>
      <h3>无反应 + 无呼吸：立即 CPR + AED</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>无反应 + 无正常呼吸（或仅濒死叹息）→ <strong>立即胸外按压，不等待</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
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
    <details class="wiz-more">
      <summary>儿童 / 婴儿差异（点击展开）</summary>
      <table class="wiz-table">
        <thead><tr><th>项目</th><th>成人</th><th>儿童（1 岁至青春期）</th><th>婴儿（&lt; 1 岁）</th></tr></thead>
        <tbody>
          <tr><td>按压深度</td><td>5～6 cm</td><td>约 5 cm（≥ 1/3 胸廓前后径）</td><td>约 4 cm（≥ 1/3 胸廓前后径）</td></tr>
          <tr><td>按压手法</td><td>双手掌根</td><td>单手或双手掌根</td><td>两指 / 双拇指环抱</td></tr>
          <tr><td>按压通气比</td><td>30:2</td><td>单人 30:2；双人 15:2</td><td>单人 30:2；双人 15:2</td></tr>
          <tr><td>人工呼吸</td><td>口对口</td><td>口对口</td><td>口对口鼻</td></tr>
        </tbody>
      </table>
    </details>
    <div class="wiz-stop">
      <b>STOP / 终止条件</b>
      <ul>
        <li>伤员恢复呼吸或出现明显反应。</li>
        <li>急救人员接手。</li>
        <li>AED 提示停止分析或电击。</li>
      </ul>
    </div>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不掐人中、不喂水、不等待。</li>
        <li>AED 分析心律和电击时，所有人不得接触伤员。</li>
        <li>不因害怕做错而不敢按压。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#breathe2" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="coma" data-step="coma" data-title="昏迷" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">HANDOVER</span>
      <h3>无反应，但有正常呼吸</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>保持气道通畅，取<strong>稳定侧卧位</strong>，立即拨打 120。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3F.1</td><td>呼吸？</td><td>持续观察呼吸；无呼吸立即转为 CPR。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.2</td><td>体位？</td><td>稳定侧卧位，头略后仰，保持气道通畅。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.3</td><td>清理？</td><td>清除口鼻异物，取下假牙。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.4</td><td>呼救？</td><td>拨打 120，观察面色、呼吸和脉搏。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.5</td><td>保暖？</td><td>覆盖衣物或毯子，避免受凉。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不喂水、不喂食、不喂药。</li>
        <li>不掐人中，不让昏迷者仰卧不管。</li>
        <li>怀疑脊柱损伤时，不随意翻动，等待专业救援。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#breathe2" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="seizure" data-step="seizure" data-title="抽搐" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">PROTECT</span>
      <h3>正在抽搐：保护头部，不要按压</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>移开危险物品，保护头部；<strong>不要往口中塞任何东西</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3S.1</td><td>保护？</td><td>移开周围危险物品，头下垫软物。</td><td><input type="checkbox"></td></tr>
        <tr><td>3S.2</td><td>松解？</td><td>解开衣领、腰带，保持气道通畅。</td><td><input type="checkbox"></td></tr>
        <tr><td>3S.3</td><td>计时？</td><td>记录发作开始时间，观察持续多久。</td><td><input type="checkbox"></td></tr>
        <tr><td>3S.4</td><td>侧卧？</td><td>抽搐停止后，转为稳定侧卧位。</td><td><input type="checkbox"></td></tr>
        <tr><td>3S.5</td><td>呼救？</td><td>超过 5 分钟、反复发作或受伤 → 立即 120。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不强行按压肢体，不往口中塞筷子、毛巾或手指。</li>
        <li>不掐人中，不喂水喂药。</li>
        <li>不在抽搐时强行搬动，除非现场有危险。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#assess" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="airway" data-step="airway" data-title="气道梗阻" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">AIRWAY</span>
      <h3>不能说话、抓喉、发绀：气道梗阻</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>完全梗阻 → 立即腹部冲击；婴儿 → 背拍 5 次 + 胸压 5 次；无意识 → 立即 CPR。</li></ul>
    </div>
    <div class="wiz-gate">
      <div class="wiz-gate-title">判断门 · 能咳嗽 / 能说话？</div>
      <div class="wiz-gate-row"><span class="wiz-go">轻度</span>能咳嗽、能说话 → 鼓励咳嗽，密切观察；不强行干预。</div>
      <div class="wiz-gate-row"><span class="wiz-stop">重度</span>不能咳嗽、不能说话、面色发绀 → 立即 120 + 冲击。</div>
      <div class="wiz-gate-row"><span class="wiz-stop">无意识</span>立即 CPR；每次开放气道检查异物。</div>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>对象</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3B.1</td><td>成人</td><td>站在身后，一手握拳，拳眼置于肚脐上方、剑突下方；另一手包住拳头，快速向内向上冲击腹部。</td><td><input type="checkbox"></td></tr>
        <tr><td>3B.2</td><td>孕妇 / 肥胖者</td><td>改为胸部冲击：双手在胸骨下半部快速向内冲击。</td><td><input type="checkbox"></td></tr>
        <tr><td>3B.3</td><td>婴儿</td><td>俯卧头低脚高，两肩胛骨之间拍击 5 次；翻转仰卧，两乳头连线中点下方按压 5 次；交替进行。</td><td><input type="checkbox"></td></tr>
        <tr><td>3B.4</td><td>无意识</td><td>放平，立即 CPR；每次开放气道时检查口腔。</td><td><input type="checkbox"></td></tr>
        <tr><td>3B.5</td><td>独自一人</td><td>用自己的拳头冲击腹部，或借助椅背、桌边缘压迫上腹部。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不盲目用手指掏挖看不见的异物。</li>
        <li>不倒挂控水、不剧烈拍背。</li>
        <li>不给还能说话的伤员强行灌水、塞食物。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#breathe" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="dyspnea" data-step="dyspnea" data-title="呼吸困难" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">BREATHING</span>
      <h3>有反应但呼吸困难</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>保持气道通畅，取<strong>半坐位</strong>，立即拨打 120。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3D.1</td><td>体位？</td><td>半坐位或坐位，身体前倾，双手支撑。</td><td><input type="checkbox"></td></tr>
        <tr><td>3D.2</td><td>松解？</td><td>解开衣领、腰带，保持空气流通。</td><td><input type="checkbox"></td></tr>
        <tr><td>3D.3</td><td>用药？</td><td>如伤员随身携带支气管扩张喷雾剂且有医嘱，协助使用。</td><td><input type="checkbox"></td></tr>
        <tr><td>3D.4</td><td>观察？</td><td>观察意识、呼吸和面色；准备心肺复苏。</td><td><input type="checkbox"></td></tr>
        <tr><td>3D.5</td><td>呼救？</td><td>症状不缓解或加重 → 立即 120。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不强行让伤员平卧。</li>
        <li>不喂水、不喂食。</li>
        <li>不给没有医嘱的药物。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#breathe" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="bleeding" data-step="bleeding" data-title="严重出血" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">BLEEDING</span>
      <h3>严重出血：先止血</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>用敷料或干净布料<strong>直接压迫伤口</strong>，持续约 10 分钟。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3C.1</td><td>防护？</td><td>戴手套，避免直接接触血液。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.2</td><td>直接压迫？</td><td>敷料直接压在伤口上，持续约 10 分钟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.3</td><td>加压包扎？</td><td>出血未止，在敷料外加压包扎；不频繁揭开。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.4</td><td>止血带？</td><td>仅四肢大动脉出血且其他方法无效时使用；加衬垫；记录时间；每 40～50 分钟放松 2～3 分钟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.5</td><td>查血运？</td><td>露出指（趾）端，查颜色、温度、感觉、运动。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.6</td><td>抗休克？</td><td>平卧、保暖；无禁忌时抬高下肢 20～30 度。</td><td><input type="checkbox"></td></tr>
        <tr><td>3C.7</td><td>异物？</td><td>插入伤口的异物不拔出，周围固定后送医。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-stop">
      <b>STOP / 立即拨打 120</b>
      <ul>
        <li>喷射状出血，或敷料迅速被血液浸透。</li>
        <li>使用止血带仍不能有效止血。</li>
        <li>面色苍白、四肢湿冷、脉搏细速、意识模糊。</li>
      </ul>
    </div>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不在伤口上撒药粉、香灰、泥土。</li>
        <li>不用细绳、铁丝代替止血带。</li>
        <li>不随意拔出插入伤口的异物。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#triage" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="chest" data-step="chest" data-title="胸痛" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">CHEST</span>
      <h3>胸痛 / 疑似心肌梗死</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>立即停止活动，安静休息，<strong>拨打 120</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3E.1</td><td>停止活动？</td><td>安静休息，取半坐位或舒适体位。</td><td><input type="checkbox"></td></tr>
        <tr><td>3E.2</td><td>呼救？</td><td>立即拨打 120；不自行驾车送医。</td><td><input type="checkbox"></td></tr>
        <tr><td>3E.3</td><td>松解？</td><td>解开衣领、腰带，保持空气流通。</td><td><input type="checkbox"></td></tr>
        <tr><td>3E.4</td><td>用药？</td><td>仅有医嘱且随身携带硝酸甘油时，协助舌下含服；否则不给药。</td><td><input type="checkbox"></td></tr>
        <tr><td>3E.5</td><td>监测？</td><td>观察意识、呼吸；发生心搏骤停立即 CPR。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-stop">
      <b>STOP / 立即拨打 120</b>
      <ul>
        <li>胸痛持续超过 15 分钟，休息或含服硝酸甘油不缓解。</li>
        <li>伴大汗、恶心、濒死感，或疼痛放射至左肩、左臂、下颌。</li>
      </ul>
    </div>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不让伤员步行、爬楼或自行驾车。</li>
        <li>不随意搬动、不喂水喂食。</li>
        <li>不给没有医嘱的人乱服硝酸甘油或其他药物。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#triage" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="stroke" data-step="stroke" data-title="卒中" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">FAST</span>
      <h3>疑似脑卒中：记录时间，立即 120</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>记录<strong>最后正常时间</strong>，立即拨打 120。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3F.1</td><td><strong>F</strong> · Face</td><td>让伤员微笑，观察口角是否歪斜、面部是否不对称。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.2</td><td><strong>A</strong> · Arms</td><td>让伤员双臂平举，观察一侧是否无力下垂。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.3</td><td><strong>S</strong> · Speech</td><td>让伤员说一句完整的话，观察是否含糊不清。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.4</td><td><strong>T</strong> · Time</td><td>记录最后正常时间，立即拨打 120。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.5</td><td>体位？</td><td>平卧，头偏向一侧，清除口鼻异物或假牙。</td><td><input type="checkbox"></td></tr>
        <tr><td>3F.6</td><td>禁食？</td><td>不喂水、不喂食、不自行喂药。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不掐人中、不扎手指放血、不拍打胳膊。</li>
        <li>不喂安宫牛黄丸等药物。</li>
        <li>不因症状暂时缓解就取消 120。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#triage" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="heat" data-step="heat" data-title="中暑" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">HEAT</span>
      <h3>中暑：先降温</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>迅速移到阴凉通风处，<strong>立即开始降温</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3H.1</td><td>转移？</td><td>移到阴凉通风处，解开或脱去衣物。</td><td><input type="checkbox"></td></tr>
        <tr><td>3H.2</td><td>降温？</td><td>湿毛巾擦拭、扇风；冰袋敷颈部、腋下、腹股沟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3H.3</td><td>补液？</td><td>意识清醒者少量多次补充淡盐水或含电解质饮料。</td><td><input type="checkbox"></td></tr>
        <tr><td>3H.4</td><td>呼救？</td><td>高热、无汗、昏迷、抽搐 → 立即 120，边降温边送医。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不给昏迷者喂水。</li>
        <li>不大量饮用冰水，不用酒精擦拭全身。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#env" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="drowning" data-step="drowning" data-title="溺水" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">WATER</span>
      <h3>溺水：先保证自身安全</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>优先使用救生圈、竹竿、绳索<strong>间接救援</strong>，不盲目下水。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3I.1</td><td>自身安全？</td><td>岸上救援优先；必须下水时做好防护并有人接应。</td><td><input type="checkbox"></td></tr>
        <tr><td>3I.2</td><td>清理？</td><td>上岸后检查意识和呼吸，清理口鼻泥沙、水草。</td><td><input type="checkbox"></td></tr>
        <tr><td>3I.3</td><td>CPR？</td><td>无呼吸或仅濒死叹息 → 立即 CPR，尽快给予人工呼吸。</td><td><input type="checkbox"></td></tr>
        <tr><td>3I.4</td><td>呼救？</td><td>拨打 120，注意保暖。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不倒挂控水或长时间控水，以免延误抢救。</li>
        <li>不因为溺水者“还有气”就忽略后续观察。</li>
        <li>不盲目下水救人，避免被拖拽。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#env" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="electric" data-step="electric" data-title="触电" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--stop">ELECTRIC</span>
      <h3>触电：先断电，再救人</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li><strong>先切断电源</strong>或用干燥绝缘物挑开电线，再接触伤员。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3J.1</td><td>断电？</td><td>切断电源，或用干燥木棍、塑料等绝缘物挑开电线。</td><td><input type="checkbox"></td></tr>
        <tr><td>3J.2</td><td>接触？</td><td>确认安全后再接触伤员，不直接用手拉。</td><td><input type="checkbox"></td></tr>
        <tr><td>3J.3</td><td>CPR？</td><td>检查意识和呼吸；心搏骤停立即 CPR。</td><td><input type="checkbox"></td></tr>
        <tr><td>3J.4</td><td>送医？</td><td>处理电烧伤，覆盖干净敷料，拨打 120。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不在潮湿地面贸然施救。</li>
        <li>不用金属或潮湿物品挑电线。</li>
        <li>不因伤员清醒就拒绝送医，电击可能导致迟发性心律失常。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#env" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="trauma" data-step="trauma" data-title="创伤" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">TRAUMA</span>
      <h3>创伤 / 骨折 / 烧烫伤</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>先止血、包扎，再固定、搬运。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3T.1</td><td>顺序？</td><td>先止血、包扎，再固定、搬运。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.2</td><td>固定？</td><td>夹板长度超过骨折上下两个关节；加衬垫；松紧适宜。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.3</td><td>血运？</td><td>露出指（趾）端，查颜色、温度、感觉、运动。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.4</td><td>烧烫伤？</td><td>冲、脱、泡、盖、送；冷水冲洗 15～30 分钟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.5</td><td>断肢？</td><td>干净敷料包裹 → 干燥塑料袋 → 冰水混合物；不直接浸水或冰水。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.6</td><td>异物 / 内脏？</td><td>异物不拔出，固定后送医；内脏脱出不还纳，覆盖保护。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.7</td><td>脊柱？</td><td>保持头颈躯干一条直线；硬板担架多人平托。</td><td><input type="checkbox"></td></tr>
        <tr><td>3T.8</td><td>扭伤？</td><td>制动、冷敷（24～48 小时内）、加压包扎、抬高；不立即热敷或揉搓。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-stop">
      <b>STOP / 立即拨打 120</b>
      <ul>
        <li>大出血、开放性骨折、肢体离断。</li>
        <li>大面积烧烫伤，或面部、呼吸道烧伤。</li>
        <li>头部外伤后昏迷、呕吐、瞳孔不等大。</li>
        <li>怀疑脊柱、骨盆、胸部或腹部严重损伤。</li>
      </ul>
    </div>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不强行复位骨折，不回纳外露的骨折端。</li>
        <li>不在烧烫伤伤口上涂牙膏、酱油、香油。</li>
        <li>不挑破水疱，不将断肢直接泡在水或冰水中。</li>
        <li>不一人抱头一人抱脚搬运疑似脊柱损伤者。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#triage" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="syncope" data-step="syncope" data-title="晕厥" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">SYNCOPE</span>
      <h3>晕厥：平卧，抬高下肢</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>平卧，<strong>抬高下肢 20～30 度</strong>，松解衣领。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3K.1</td><td>体位？</td><td>平卧，抬高下肢 20～30 度。</td><td><input type="checkbox"></td></tr>
        <tr><td>3K.2</td><td>松解？</td><td>松解衣领、腰带，保持通风。</td><td><input type="checkbox"></td></tr>
        <tr><td>3K.3</td><td>起身？</td><td>清醒后不要立即站立，先坐一会儿再慢慢起身。</td><td><input type="checkbox"></td></tr>
        <tr><td>3K.4</td><td>呼救？</td><td>超过 1～2 分钟不醒、反复晕厥或伴胸痛、心悸 → 120。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不立即扶起或让伤员站立。</li>
        <li>不喂水、不喂食。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#other" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="hypoglycemia" data-step="hypoglycemia" data-title="低血糖" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">SUGAR</span>
      <h3>低血糖：清醒就给糖</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>伤员清醒且能吞咽 → 立即给含糖食物或饮料。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3L.1</td><td>清醒？</td><td>能吞咽时，给糖水、果汁或糖果。</td><td><input type="checkbox"></td></tr>
        <tr><td>3L.2</td><td>复测？</td><td>15 分钟后不缓解，可再次给糖，并拨打 120。</td><td><input type="checkbox"></td></tr>
        <tr><td>3L.3</td><td>昏迷？</td><td>不喂食，保持气道通畅，立即送医。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不给昏迷者喂食、喂水。</li>
        <li>不给予无糖饮料或代糖食品。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#other" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="bite" data-step="bite" data-title="动物咬伤" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">BITE</span>
      <h3>动物咬伤 / 抓伤</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>肥皂水和流动清水交替冲洗伤口<strong>至少 15 分钟</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3M.1</td><td>冲洗？</td><td>肥皂水和流动清水交替冲洗至少 15 分钟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3M.2</td><td>消毒？</td><td>用碘伏或酒精消毒伤口。</td><td><input type="checkbox"></td></tr>
        <tr><td>3M.3</td><td>就医？</td><td>尽快到正规医疗机构接种狂犬病疫苗。</td><td><input type="checkbox"></td></tr>
        <tr><td>3M.4</td><td>严重？</td><td>严重咬伤还需注射狂犬病免疫球蛋白。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不用嘴吸吮伤口，不用力挤压。</li>
        <li>不因“家养动物”而忽视暴露处置。</li>
        <li>伤口一般不要立即缝合包扎，除非出血严重或医生判断需要。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#other" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="poison" data-step="poison" data-title="中毒" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--info">POISON</span>
      <h3>中毒：先脱离毒源</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>先脱离毒源，保持气道通畅，<strong>拨打 120</strong>。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>类型</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3N.1</td><td>吸入</td><td>迅速移到通风处，松解衣领，保持气道通畅。</td><td><input type="checkbox"></td></tr>
        <tr><td>3N.2</td><td>皮肤</td><td>脱去污染衣物，用大量清水冲洗皮肤至少 15 分钟。</td><td><input type="checkbox"></td></tr>
        <tr><td>3N.3</td><td>食入</td><td>意识清醒者可少量饮水，不盲目催吐；保留毒物或呕吐物。</td><td><input type="checkbox"></td></tr>
        <tr><td>3N.4</td><td>昏迷</td><td>保持稳定侧卧位，防止误吸，立即送医。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不盲目催吐，尤其是强酸、强碱、石油类中毒。</li>
        <li>不给昏迷者喂水。</li>
        <li>不丢弃可疑毒物包装或呕吐物，交给医生判断。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#other" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>

  <section class="wiz-step wiz-step--end" id="general" data-step="general" data-title="其他" data-kind="end">
    <div class="wiz-end-head">
      <span class="wiz-tag wiz-tag--go">GENERAL</span>
      <h3>其他 / 不确定：呼叫 120，持续观察</h3>
    </div>
    <div class="wiz-memory">
      <span class="wiz-memory-title">MEMORY ITEM · 立即执行</span>
      <ul><li>拨打 120，保持气道通畅，<strong>持续观察</strong>意识与呼吸。</li></ul>
    </div>
    <table class="wiz-table">
      <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
      <tbody>
        <tr><td>3O.1</td><td>呼救？</td><td>拨打 120，说明地点、伤情、人数和联系方式。</td><td><input type="checkbox"></td></tr>
        <tr><td>3O.2</td><td>气道？</td><td>保持气道通畅；昏迷有呼吸者取稳定侧卧位。</td><td><input type="checkbox"></td></tr>
        <tr><td>3O.3</td><td>搬动？</td><td>不随意搬动；怀疑脊柱损伤时保持轴线。</td><td><input type="checkbox"></td></tr>
        <tr><td>3O.4</td><td>保暖？</td><td>覆盖衣物或毯子，避免受凉。</td><td><input type="checkbox"></td></tr>
        <tr><td>3O.5</td><td>记录？</td><td>记录发病时间、意识、呼吸和已采取措施。</td><td><input type="checkbox"></td></tr>
        <tr><td>3O.6</td><td>CPR？</td><td>无反应、无呼吸 → 立即心肺复苏。</td><td><input type="checkbox"></td></tr>
      </tbody>
    </table>
    <div class="wiz-caution">
      <b>CAUTION / 禁忌</b>
      <ul>
        <li>不喂水、不喂食、不随意给药。</li>
        <li>不因症状缓解就取消 120。</li>
        <li>不掐人中、不盲目搬动。</li>
      </ul>
    </div>
    <div class="wiz-nav">
      <a class="wiz-btn" href="#triage" data-back>← 返回上一步</a>
      <a class="wiz-btn wiz-btn--ghost" href="#start" data-restart>↺ 重新开始</a>
    </div>
  </section>
</div>

<style>
.wiz {
  margin: 1rem 0 1.5rem;
  scroll-margin-top: 5rem;
}
.wiz-bar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 1rem;
  background: #101418;
  color: #f5f5f5;
  border-radius: 12px;
  padding: .9rem 1.05rem;
  border-left: 6px solid #d32f2f;
}
.wiz-kicker {
  display: block;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .66rem;
  letter-spacing: .14em;
  color: #ffb74d;
  font-weight: 700;
}
.wiz-bar-title {
  display: block;
  font-size: 1.15rem;
  font-weight: 800;
  margin-top: .1rem;
}
.wiz-sos {
  flex: none;
  background: #d32f2f;
  color: #fff !important;
  text-decoration: none;
  font-weight: 800;
  padding: .6rem .95rem;
  border-radius: 8px;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
.wiz-sos:hover { background: #b71c1c; }
.wiz-status {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: .5rem .8rem;
  margin: .7rem 0;
  font-size: .78rem;
  color: var(--md-default-fg-color--light);
}
.wiz-progress {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 800;
  color: #d32f2f;
}
.wiz-trail {
  flex: 1 1 12rem;
}
.wiz-restart {
  cursor: pointer;
  border: 1px solid var(--md-default-fg-color--lightest);
  background: var(--md-code-bg-color);
  color: var(--md-default-fg-color);
  font-size: .75rem;
  font-weight: 700;
  padding: .35rem .6rem;
  border-radius: 6px;
}
.wiz-restart:hover { border-color: #d32f2f; }
.wiz-fallback {
  border-left: 4px solid #f57c00;
  background: rgba(245, 124, 0, .08);
  padding: .5rem .75rem;
  font-size: .8rem;
  border-radius: 6px;
}
.wiz-legend {
  display: flex;
  flex-wrap: wrap;
  gap: .5rem 1rem;
  font-size: .72rem;
  color: var(--md-default-fg-color--light);
  margin: .2rem 0 .8rem;
}
.wiz-legend span {
  display: inline-flex;
  align-items: center;
  gap: .3rem;
}
.wiz-dot {
  width: .5rem;
  height: .5rem;
  border-radius: 50%;
  display: inline-block;
}
.wiz-dot--red { background: #d32f2f; }
.wiz-dot--amber { background: #f57c00; }
.wiz-dot--green { background: #2e7d32; }
.wiz-step {
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 12px;
  padding: 1rem 1.05rem;
  margin: .8rem 0;
  background: var(--md-default-bg-color);
  scroll-margin-top: 5rem;
}
.wiz-step[hidden] { display: none !important; }
.wiz-step--end { border-left: 6px solid #d32f2f; }
.wiz-q {
  display: flex;
  align-items: baseline;
  gap: .6rem;
}
.wiz-q-no {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 800;
  font-size: .72rem;
  color: #fff;
  background: #d32f2f;
  padding: .15rem .45rem;
  border-radius: 4px;
}
.wiz-q h3 {
  margin: 0;
  font-size: 1.08rem;
}
.wiz-hint {
  margin: .5rem 0 .8rem;
  font-size: .86rem;
}
.wiz-opts {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: .6rem;
}
.wiz-opt {
  display: flex;
  flex-direction: column;
  gap: .2rem;
  padding: .8rem .9rem;
  border-radius: 10px;
  border: 1px solid var(--md-default-fg-color--lightest);
  border-left: 5px solid #1976d2;
  background: var(--md-default-bg-color);
  color: var(--md-default-fg-color) !important;
  text-decoration: none;
  transition: .15s ease;
}
.wiz-opt:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(0, 0, 0, .08);
}
.wiz-opt--go { border-left-color: #2e7d32; }
.wiz-opt--stop { border-left-color: #d32f2f; }
.wiz-opt-head {
  display: flex;
  align-items: center;
  gap: .45rem;
}
.wiz-opt-key {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex: none;
  width: 1.3rem;
  height: 1.3rem;
  border-radius: 4px;
  background: var(--md-code-bg-color);
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .7rem;
  font-weight: 800;
}
.wiz-opt-main {
  font-size: .96rem;
  font-weight: 700;
}
.wiz-opt-sub {
  font-size: .76rem;
  color: var(--md-default-fg-color--light);
}
.wiz-opt-go {
  margin-top: .25rem;
  font-size: .72rem;
  font-weight: 700;
  opacity: .7;
}
.wiz-end-head {
  display: flex;
  align-items: center;
  gap: .55rem;
  margin-bottom: .5rem;
}
.wiz-end-head h3 {
  margin: 0;
  font-size: 1.02rem;
}
.wiz-tag {
  flex: none;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .68rem;
  font-weight: 800;
  color: #fff;
  padding: .15rem .45rem;
  border-radius: 4px;
}
.wiz-tag--stop { background: #d32f2f; }
.wiz-tag--go { background: #2e7d32; }
.wiz-tag--info { background: #1976d2; }
.wiz-memory {
  border: 1px solid rgba(211, 47, 47, .45);
  border-left: 6px solid #d32f2f;
  background: rgba(211, 47, 47, .07);
  border-radius: 10px;
  padding: .65rem .85rem;
  margin: .7rem 0;
}
.wiz-memory-title {
  display: block;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .7rem;
  font-weight: 800;
  letter-spacing: .08em;
  color: #d32f2f;
  margin-bottom: .3rem;
}
.wiz-memory ul {
  margin: 0;
  padding-left: 1.1rem;
}
.wiz-memory li {
  margin: .2rem 0;
  font-size: .84rem;
}
.wiz-gate {
  border: 1px solid var(--md-default-fg-color--lightest);
  border-radius: 10px;
  padding: .65rem .85rem;
  margin: .7rem 0;
  background: var(--md-code-bg-color);
}
.wiz-gate-title {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .7rem;
  font-weight: 800;
  letter-spacing: .08em;
  margin-bottom: .3rem;
}
.wiz-gate-row {
  font-size: .82rem;
  margin: .18rem 0;
}
.wiz-go,
.wiz-stop {
  display: inline-block;
  color: #fff;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 800;
  font-size: .68rem;
  padding: .08rem .38rem;
  border-radius: 4px;
  margin-right: .25rem;
}
.wiz-go { background: #2e7d32; }
.wiz-stop { background: #d32f2f; }
.wiz-table {
  width: 100%;
  border-collapse: collapse;
  margin: .6rem 0 .9rem;
  font-size: .82rem;
}
.wiz-table th {
  background: var(--md-code-bg-color);
  text-align: left;
  font-size: .7rem;
  letter-spacing: .03em;
  padding: .4rem .5rem;
  border: 1px solid var(--md-default-fg-color--lightest);
}
.wiz-table td {
  padding: .42rem .5rem;
  border: 1px solid var(--md-default-fg-color--lightest);
  vertical-align: top;
  line-height: 1.5;
}
.wiz-table td:first-child {
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-weight: 700;
  white-space: nowrap;
  color: var(--md-default-fg-color--light);
}
.wiz-table td:last-child {
  text-align: center;
  width: 3.1rem;
}
.wiz-table input[type="checkbox"] {
  width: 1.05rem;
  height: 1.05rem;
  accent-color: #d32f2f;
  cursor: pointer;
}
.wiz-table tr:has(input:checked) td { opacity: .5; }
.wiz-table tr:has(input:checked) td:last-child { opacity: 1; }
.wiz-stop {
  display: block;
  border-left: 6px solid #d32f2f;
  background: rgba(211, 47, 47, .06);
  border-radius: 8px;
  padding: .55rem .8rem;
  margin: .6rem 0;
  font-size: .82rem;
  color: var(--md-default-fg-color);
}
.wiz-stop b {
  display: block;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .7rem;
  letter-spacing: .06em;
  color: #d32f2f;
  margin-bottom: .2rem;
}
.wiz-stop ul {
  margin: .15rem 0 0;
  padding-left: 1.1rem;
}
.wiz-stop li { margin: .15rem 0; }
.wiz-caution {
  border-left: 6px solid #f57c00;
  background: rgba(245, 124, 0, .08);
  border-radius: 8px;
  padding: .55rem .8rem;
  margin: .6rem 0;
  font-size: .82rem;
}
.wiz-caution b {
  display: block;
  font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  font-size: .7rem;
  letter-spacing: .06em;
  color: #e65100;
  margin-bottom: .2rem;
}
.wiz-caution ul {
  margin: .15rem 0 0;
  padding-left: 1.1rem;
}
.wiz-caution li { margin: .15rem 0; }
.wiz-more {
  margin: .5rem 0;
}
.wiz-more summary {
  cursor: pointer;
  font-size: .82rem;
  font-weight: 700;
}
.wiz-nav {
  display: flex;
  flex-wrap: wrap;
  gap: .5rem;
  margin-top: .9rem;
}
.wiz-btn {
  display: inline-block;
  padding: .45rem .8rem;
  border-radius: 7px;
  background: #d32f2f;
  color: #fff !important;
  font-size: .78rem;
  font-weight: 700;
  text-decoration: none;
}
.wiz-btn:hover { background: #b71c1c; }
.wiz-btn--ghost {
  background: var(--md-code-bg-color);
  color: var(--md-default-fg-color) !important;
  border: 1px solid var(--md-default-fg-color--lightest);
}
.wiz-btn--ghost:hover { border-color: #d32f2f; }
@media (max-width: 600px) {
  .wiz-bar { flex-direction: column; align-items: flex-start; }
  .wiz-table { font-size: .76rem; }
  .wiz-table th, .wiz-table td { padding: .32rem .38rem; }
}
@media print {
  .wiz-step[hidden] { display: block !important; }
  .wiz-nav, .wiz-restart, .wiz-sos { display: none; }
  .wiz-step { break-inside: avoid; }
  .wiz-bar { background: #fff; color: #000; border: 2px solid #000; }
}
</style>

## 交接清单

<table class="wiz-table">
  <thead><tr><th>#</th><th>交接项目（Challenge）</th><th>内容（Response）</th><th>完成</th></tr></thead>
  <tbody>
    <tr><td>4.1</td><td>时间？</td><td>受伤时间、发病时间、发现时间。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.2</td><td>意识？</td><td>意识、呼吸、脉搏、面色变化。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.3</td><td>伤情？</td><td>出血部位、伤口情况、骨折部位。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.4</td><td>处置？</td><td>CPR 开始时间、AED 电击次数、止血带绑扎时间。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.5</td><td>病史？</td><td>姓名、年龄、过敏史、既往病史、用药情况（如知道）。</td><td><input type="checkbox"></td></tr>
    <tr><td>4.6</td><td>现场？</td><td>是否还有其他伤员或危险因素。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

## 120 话术

<table class="wiz-table">
  <thead><tr><th>顺序</th><th>内容</th><th>示例</th></tr></thead>
  <tbody>
    <tr><td>1</td><td>地点</td><td>“我在××路××号××小区×号楼×单元××室，附近有××标志物。”</td></tr>
    <tr><td>2</td><td>伤情</td><td>“有人晕倒 / 车祸 / 出血 / 胸痛；现在无意识、无呼吸 / 有呼吸但不能说话。”</td></tr>
    <tr><td>3</td><td>人数</td><td>“现场共有×名伤员，其中×人伤情较重。”</td></tr>
    <tr><td>4</td><td>已采取措施</td><td>“我正在做心肺复苏 / 止血 / 包扎。”</td></tr>
    <tr><td>5</td><td>联系方式</td><td>“我的电话是×××，请保持联系。”</td></tr>
  </tbody>
</table>

<table class="wiz-table">
  <thead><tr><th>#</th><th>检查项目（Challenge）</th><th>动作标准（Response）</th><th>完成</th></tr></thead>
  <tbody>
    <tr><td>5.1</td><td>说清楚？</td><td>确认调度员听清地址和伤情后，再挂断电话。</td><td><input type="checkbox"></td></tr>
    <tr><td>5.2</td><td>接应？</td><td>派人到路口或小区门口接应救护车。</td><td><input type="checkbox"></td></tr>
    <tr><td>5.3</td><td>畅通？</td><td>保持电话畅通，按调度员指导操作。</td><td><input type="checkbox"></td></tr>
  </tbody>
</table>

!!! tip "最后提醒"
    急救的核心顺序是：**先呼救、再施救、不帮倒忙**。本检查单可打印备用，但请务必参加正规红十字救护员培训，在模型上练习心肺复苏、AED、止血包扎和骨折固定。
