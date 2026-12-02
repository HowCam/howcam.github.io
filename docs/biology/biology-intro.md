# 生物

本栏目收录初中生物知识清单、高中生物知识清单与知识点导图。

## 内容概览

- 初中部分：初中生物知识清单。
- 高中部分：必修一《分子与细胞》、必修二《遗传与进化》、选择性必修一《稳态与调节》、选择性必修三《生物技术与工程》的知识清单。
- 高中知识树：可搜索、缩放的高中生物知识点导图。

> 桌面端请使用左侧目录跳转；移动端请点击左上角菜单按钮打开目录。

## 高中知识树

<!-- BIO_TREE_START -->
<div class="bio-tree">
  <div class="bt-toolbar">
    <input id="bio-tree-search" type="search" placeholder="搜索知识点，如：稳态、生长素、减数分裂" autocomplete="off" aria-label="搜索知识点">
    <span class="bt-stat" id="bio-tree-stat"></span>
  </div>
  <div class="bt-legend" id="bio-tree-legend"></div>
  <div class="bt-map-wrap">
    <svg id="bio-tree-map" xmlns="http://www.w3.org/2000/svg"></svg>
    <div class="bt-empty" id="bio-tree-empty">没有找到匹配的知识点</div>
  </div>
  <div class="bt-info">共 5 册 · 22 章 · 283 个知识点（407 个节点） · 高中生物知识导图</div>
</div>
<style>
.bio-tree{
  --bt-bg:var(--md-default-bg-color,#fff);
  --bt-fg:var(--md-default-fg-color,#24292f);
  --bt-muted:var(--md-default-fg-color--light,#667085);
  --bt-line:var(--md-divider-color,rgba(0,0,0,.16));
  --bt-primary:var(--md-primary-fg-color,#4caf50);
  --bt-accent:var(--md-accent-fg-color,#ff5722);
  --bt-bk0:var(--md-primary-fg-color,#4caf50); --bt-bk0bg:#e8f5e9;
  --bt-bk1:#2196f3; --bt-bk1bg:#e3f2fd;
  --bt-bk2:#9c27b0; --bt-bk2bg:#f3e5f5;
  --bt-bk3:#ff9800; --bt-bk3bg:#fff3e0;
  --bt-bk4:#009688; --bt-bk4bg:#e0f2f1;
  --bt-root:#37474f; --bt-rootbg:#fff;
  color:var(--bt-fg);
  font-family:"LXGW WenKai Screen",-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;
  margin:1.2rem 0 1.6rem;
}
html[data-md-color-scheme="slate"] .bio-tree{
  --bt-line:rgba(255,255,255,.16);
  --bt-primary:#81c784; --bt-bk0:#81c784; --bt-bk0bg:#1d3322;
  --bt-bk1:#64b5f6; --bt-bk1bg:#17293b;
  --bt-bk2:#ce93d8; --bt-bk2bg:#2d1f37;
  --bt-bk3:#ffb74d; --bt-bk3bg:#3a2a17;
  --bt-bk4:#4db6ac; --bt-bk4bg:#16332f;
  --bt-root:#cfd8dc; --bt-rootbg:#2a3033;
}
.bio-tree *{box-sizing:border-box}
.bio-tree .bt-toolbar{display:flex;flex-wrap:wrap;gap:.6rem;align-items:center;margin-bottom:.6rem}
.bio-tree input[type=search]{flex:1 1 18rem;min-width:12rem;padding:.5rem .75rem;border:1px solid var(--bt-line);border-radius:.4rem;background:var(--bt-bg);color:var(--bt-fg);font:inherit;font-size:.9rem;appearance:none}
.bio-tree input[type=search]:focus{outline:none;border-color:var(--bt-primary);box-shadow:0 0 0 3px var(--bt-bk0bg)}
.bio-tree .bt-stat{font-size:.8rem;color:var(--bt-muted)}
.bio-tree .bt-legend{display:flex;flex-wrap:wrap;gap:.8rem;margin:.2rem 0 .7rem;font-size:.78rem;color:var(--bt-muted)}
.bio-tree .bt-legend span::before{content:"";display:inline-block;width:.7rem;height:.7rem;border-radius:50%;margin-right:.3rem;background:var(--c)}
.bio-tree .bt-map-wrap{position:relative;border:1px solid var(--bt-line);border-radius:.6rem;background:var(--bt-bg);overflow:hidden;height:min(68vh,720px);min-height:420px}
.bio-tree #bio-tree-map{display:block;width:100%;height:100%;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent}
.bio-tree #bio-tree-map.dragging{cursor:grabbing}
.bio-tree .map-node{cursor:pointer}
.bio-tree .map-node rect{stroke-width:1.6;transition:stroke-width .12s,filter .12s}
.bio-tree .map-node:hover rect{stroke-width:3;filter:brightness(1.06)}
.bio-tree .map-node text{font-family:inherit;font-size:13px;pointer-events:none;user-select:none;dominant-baseline:middle}
.bio-tree .map-node .node-label{letter-spacing:.2px}
.bio-tree .map-node.bk0 rect{stroke:var(--bt-bk0);fill:var(--bt-bk0bg)}
.bio-tree .map-node.bk1 rect{stroke:var(--bt-bk1);fill:var(--bt-bk1bg)}
.bio-tree .map-node.bk2 rect{stroke:var(--bt-bk2);fill:var(--bt-bk2bg)}
.bio-tree .map-node.bk3 rect{stroke:var(--bt-bk3);fill:var(--bt-bk3bg)}
.bio-tree .map-node.bk4 rect{stroke:var(--bt-bk4);fill:var(--bt-bk4bg)}
.bio-tree .map-node.root rect{stroke:var(--bt-root);fill:var(--bt-rootbg);stroke-width:2.4}
.bio-tree .map-node.root text{fill:var(--bt-root);font-weight:700;font-size:14px}
.bio-tree .map-node.dim{opacity:.23}
.bio-tree .map-node.hit rect{stroke:var(--bt-accent);stroke-width:3.4}
.bio-tree .map-node.hit text{fill:var(--bt-accent);font-weight:700}
.bio-tree .badge{font-size:10.5px;fill:var(--bt-muted);pointer-events:none;user-select:none}
.bio-tree .link{fill:none;stroke-width:1.6;opacity:.55}
.bio-tree .link.bk0{stroke:var(--bt-bk0)} .bio-tree .link.bk1{stroke:var(--bt-bk1)}
.bio-tree .link.bk2{stroke:var(--bt-bk2)} .bio-tree .link.bk3{stroke:var(--bt-bk3)}
.bio-tree .link.bk4{stroke:var(--bt-bk4)}
.bio-tree .bt-empty{position:absolute;left:50%;top:45%;transform:translate(-50%,-50%);color:var(--bt-accent);background:var(--bt-bg);padding:.5rem 1rem;border-radius:.4rem;box-shadow:0 3px 16px rgba(0,0,0,.16);display:none;font-size:.9rem}
.bio-tree .bt-info{margin-top:.6rem;text-align:center;font-size:.78rem;color:var(--bt-muted)}
@media(max-width:640px){.bio-tree .bt-map-wrap{height:70vh;min-height:360px}.bio-tree .bt-stat{margin-left:0}}

</style>
<script>
(function(){
  function boot(){
    var mount=document.getElementById("bio-tree-map");
    if(!mount||mount.__bioTreeBooted) return;
    mount.__bioTreeBooted=true;

    (function(){
      "use strict";
      var RAW=[{"name":"分子与细胞","children":[{"name":"细胞的分子组成","children":[{"name":"细胞是生命活动的基本单位","children":[{"name":"细胞的发现、细胞学说的建立、内容和发展","children":[]},{"name":"生命系统的结构层次","children":[]},{"name":"病毒","children":[]},{"name":"细胞是基本的生命系统","children":[]}]},{"name":"细胞的多样性和统一性","children":[{"name":"原核细胞和真核细胞的形态和结构的异同","children":[]},{"name":"细胞的多样性和统一性","children":[]}]},{"name":"高倍显微镜观察细胞","children":[{"name":"显微镜及其使用","children":[]},{"name":"细胞观察实验","children":[]}]},{"name":"细胞中的元素、无机物、有机物","children":[{"name":"组成细胞的元素和化合物","children":[{"name":"组成细胞的元素种类","children":[]},{"name":"组成细胞的化合物","children":[]}]},{"name":"糖类、脂肪和蛋白质的检测","children":[{"name":"糖类的检测","children":[]},{"name":"脂肪的检测","children":[]},{"name":"蛋白质的检测","children":[]}]},{"name":"细胞中的水和无机盐","children":[{"name":"水在细胞中的存在形式和作用","children":[]},{"name":"无机盐的主要存在形式和作用","children":[]},{"name":"水和无机盐的作用的综合","children":[]}]},{"name":"糖类和脂质的种类及作用","children":[{"name":"糖类的组成元素","children":[]},{"name":"糖类的种类及其分布和功能","children":[]},{"name":"脂质的组成元素","children":[]},{"name":"脂质的种类及其功能","children":[]}]},{"name":"蛋白质的结构和功能","children":[{"name":"蛋白质在生命活动中的主要功能","children":[]},{"name":"氨基酸的种类和结构特点","children":[]},{"name":"蛋白质的合成——氨基酸脱水缩合","children":[]},{"name":"蛋白质分子的化学结构和空间结构","children":[]},{"name":"蛋白质变性的主要因素","children":[]},{"name":"蛋白质（多肽）的相关计算","children":[]},{"name":"蛋白质的结构和功能的综合","children":[]}]},{"name":"核酸的结构和功能","children":[{"name":"核酸的种类及其分布","children":[]},{"name":"核酸的基本组成单位","children":[]},{"name":"核酸在生命活动中的作用","children":[]},{"name":"DNA、RNA在细胞中的分布","children":[]},{"name":"DNA与RNA的异同","children":[]},{"name":"核酸的结构和功能的综合","children":[]},{"name":"生物大分子以碳链为骨架","children":[]}]}]}]},{"name":"细胞的基本结构","children":[{"name":"细胞膜的结构和功能","children":[{"name":"细胞膜的功能","children":[]},{"name":"细胞膜的成分","children":[]},{"name":"细胞膜成分和结构的探索历程","children":[]},{"name":"细胞膜的结构特点——流动镶嵌模型","children":[]}]},{"name":"细胞器的结构和功能","children":[{"name":"各类细胞器的结构和功能","children":[]},{"name":"高倍显微镜观察叶绿体与细胞质的流动","children":[]},{"name":"细胞器之间的协调配合","children":[]},{"name":"细胞生物膜系统的组成及功能","children":[]}]},{"name":"细胞核的结构和功能","children":[{"name":"细胞核的结构和功能","children":[]},{"name":"真核细胞的三维结构模型","children":[]}]}]},{"name":"细胞的物质输入与输出","children":[{"name":"被动运输","children":[{"name":"被动运输的种类及方式","children":[]},{"name":"细胞的吸水和失水","children":[]},{"name":"探究膜的透性","children":[]}]},{"name":"主动运输与胞吞、胞吐","children":[{"name":"主动运输的原理和意义","children":[]},{"name":"胞吞、胞吐的过程和意义","children":[]},{"name":"物质跨膜运输的方式及其异同","children":[]}]}]},{"name":"细胞的代谢","children":[{"name":"酶的本质、作用和特性","children":[{"name":"酶的发现历程","children":[]},{"name":"酶的本质","children":[]},{"name":"酶促反应的原理","children":[]},{"name":"酶的特性及应用","children":[]},{"name":"探究影响酶活性的条件","children":[]}]},{"name":"细胞的能量“货币”ATP","children":[{"name":"ATP的化学组成和特点","children":[]},{"name":"ATP与ADP相互转化的过程","children":[]},{"name":"ATP在生命活动中的作用和意义","children":[]}]},{"name":"细胞呼吸的原理和应用","children":[{"name":"细胞呼吸的原理","children":[{"name":"探究酵母菌的呼吸方式","children":[]},{"name":"有氧呼吸的过程和意义","children":[]},{"name":"无氧呼吸的概念与过程","children":[]}]},{"name":"细胞呼吸的应用","children":[{"name":"影响细胞呼吸的因素及其在生产和生活中的应用","children":[]}]}]},{"name":"光合作用与能量转化","children":[{"name":"光合作用的发现史","children":[]},{"name":"捕获光能的色素和结构","children":[{"name":"色素与叶绿体","children":[]},{"name":"叶绿体色素的提取和分离实验","children":[]}]},{"name":"光合作用的原理和应用","children":[{"name":"光合作用原理——光反应、暗反应及其区别与联系","children":[]},{"name":"光合作用的影响因素及应用","children":[]},{"name":"化能合成作用","children":[]}]}]}]},{"name":"细胞的生命历程","children":[{"name":"细胞增殖","children":[{"name":"细胞不能无限长大的原因","children":[]},{"name":"细胞增殖的意义和细胞周期","children":[]},{"name":"细胞增殖的方式","children":[{"name":"细胞的有丝分裂过程、特征及意义","children":[]},{"name":"细胞的无丝分裂","children":[]},{"name":"动、植物细胞有丝分裂的异同点","children":[]},{"name":"观察根尖分生区组织细胞的有丝分裂","children":[]}]}]},{"name":"细胞的分化、衰老和凋亡","children":[{"name":"细胞分化及全能性","children":[{"name":"细胞的分化","children":[]},{"name":"细胞全能性的原因及应用","children":[]},{"name":"造血干细胞的应用","children":[]}]},{"name":"细胞的衰老和死亡","children":[{"name":"细胞衰老的特征和原因","children":[]},{"name":"个体衰老与细胞衰老的关系","children":[]},{"name":"细胞死亡","children":[]},{"name":"细胞凋亡与细胞坏死的区别","children":[]},{"name":"细胞的衰老和凋亡与人类健康的关系","children":[]}]}]}]},{"name":"生物学基本知识","children":[{"name":"生物学常识","children":[]},{"name":"生物学史","children":[]},{"name":"生物学的意义","children":[]},{"name":"科学探究的过程和方法","children":[]}]}]},{"name":"遗传与进化","children":[{"name":"遗传的基本规律","children":[{"name":"基因分离定律","children":[{"name":"孟德尔遗传实验","children":[]},{"name":"一对相对性状杂交实验及“假说—演绎”分析","children":[]},{"name":"对分离现象的解释和验证","children":[]},{"name":"基因的分离定律的实质及应用","children":[]},{"name":"等位基因、基因型与表型的概念","children":[]}]},{"name":"基因的自由组合定律","children":[{"name":"两对相对性状的杂交实验","children":[]},{"name":"基因的自由组合定律的实质及应用","children":[]},{"name":"基因连锁和互换定律","children":[]}]}]},{"name":"遗传的细胞基础","children":[{"name":"减数分裂和受精作用","children":[{"name":"细胞的减数分裂","children":[]},{"name":"精子和卵子的形成过程及异同","children":[]},{"name":"受精作用","children":[]},{"name":"观察细胞的减数分裂实验","children":[]},{"name":"试管婴儿及意义","children":[]}]},{"name":"基因和染色体的关系","children":[{"name":"萨顿的假说","children":[]},{"name":"基因位于染色体上的实验证据","children":[]}]},{"name":"伴性遗传","children":[{"name":"伴性遗传","children":[]},{"name":"常见的伴性遗传病","children":[]},{"name":"伴性遗传在实践中的应用","children":[]}]}]},{"name":"遗传的分子基础","children":[{"name":"DNA是主要的遗传物质","children":[{"name":"人类对遗传物质的探究历程","children":[]},{"name":"肺炎链球菌转化实验","children":[]},{"name":"噬菌体侵染细菌实验","children":[]},{"name":"DNA是主要遗传物质","children":[]}]},{"name":"DNA的结构、复制及基因的本质","children":[{"name":"DNA的结构层次及特点","children":[]},{"name":"DNA分子的多样性和特异性","children":[]},{"name":"DNA分子的复制过程","children":[]},{"name":"证明DNA半保留复制的实验","children":[]},{"name":"基因与DNA的关系","children":[]}]},{"name":"基因的表达","children":[{"name":"遗传信息的转录和翻译","children":[]},{"name":"RNA分子的组成和种类","children":[]},{"name":"中心法则及其发展","children":[]},{"name":"基因、蛋白质与性状的关系","children":[]},{"name":"环境对遗传信息表达的影响","children":[]},{"name":"表观遗传","children":[]}]}]},{"name":"生物的变异","children":[{"name":"基因突变及基因重组","children":[{"name":"基因突变的概念、原因、特点及意义","children":[]},{"name":"基因突变的实例","children":[]},{"name":"细胞的癌变的原因及特征","children":[]},{"name":"基因重组及意义","children":[]}]},{"name":"染色体变异及应用","children":[{"name":"染色体数目的变异","children":[]},{"name":"染色体组的概念及单倍体、二倍体、多倍体","children":[]},{"name":"低温诱导染色体加倍实验","children":[]},{"name":"染色体结构的变异","children":[]}]},{"name":"人类遗传病","children":[{"name":"人类遗传病的类型及危害","children":[]},{"name":"人类遗传病的监测和预防","children":[]}]},{"name":"生物变异及育种","children":[{"name":"杂交育种","children":[]},{"name":"诱变育种","children":[]},{"name":"单倍体及多倍体育种","children":[]},{"name":"生物变异的类型综合","children":[]}]}]},{"name":"生物的进化","children":[{"name":"生物有共同祖先的证据","children":[{"name":"化石证据","children":[]},{"name":"解剖学、胚胎学和细胞与分子水平证据","children":[]}]},{"name":"适应是自然选择的结果","children":[{"name":"拉马克的进化学说","children":[]},{"name":"达尔文的自然选择学说","children":[]}]},{"name":"现代生物进化理论","children":[{"name":"种群和种群基因库","children":[]},{"name":"种群基因频率的变化","children":[]},{"name":"基因频率和基因型频率的计算","children":[]},{"name":"探究自然选择对种群基因频率变化的影响","children":[]},{"name":"探究抗生素对细菌的选择和作用","children":[]},{"name":"物种的概念 隔离与物种形成","children":[]},{"name":"协同进化与生物多样性的形成","children":[]},{"name":"现代生物进化理论及其发展","children":[]}]}]}]},{"name":"稳态与调节","children":[{"name":"人体的内环境与稳态","children":[{"name":"细胞生活的环境","children":[{"name":"体液的组成","children":[]},{"name":"内环境的组成","children":[]},{"name":"内环境的理化特性","children":[]}]},{"name":"内环境的稳态","children":[{"name":"内环境的稳态及调节机制","children":[]},{"name":"生物体维持pH稳定的机制实验","children":[]},{"name":"内环境稳态的意义","children":[]}]}]},{"name":"动物生命活动的调节","children":[{"name":"神经调节","children":[{"name":"神经调节的结构基础","children":[{"name":"神经系统的结构","children":[]},{"name":"组成神经系统的细胞","children":[]}]},{"name":"神经调节的基本方式","children":[{"name":"反射的过程","children":[]},{"name":"反射弧各部分组成及功能","children":[]},{"name":"条件反射与非条件反射","children":[]}]},{"name":"神经冲动的产生和传导","children":[{"name":"兴奋在神经纤维上的传导","children":[]},{"name":"兴奋在神经元之间的传递","children":[]},{"name":"细胞膜内外在各种状态下的电位情况","children":[]},{"name":"兴奋剂、毒品的危害","children":[]}]},{"name":"神经系统的分级调节","children":[]},{"name":"人脑的高级功能","children":[{"name":"语言功能及其分区","children":[]},{"name":"人脑的其他功能","children":[]}]}]},{"name":"体液调节","children":[{"name":"激素及内分泌系统","children":[{"name":"激素的发现和研究实例","children":[]},{"name":"内分泌系统的组成和功能","children":[]}]},{"name":"激素调节的过程","children":[{"name":"血糖平衡调节","children":[]},{"name":"激素的分级调节与反馈调节","children":[]},{"name":"激素调节的特点","children":[]},{"name":"其他体液成分参与稳态的调节","children":[]}]},{"name":"体液调节与神经调节的关系","children":[{"name":"体液调节与神经调节的比较","children":[]},{"name":"体液调节与神经调节的协调——体温调节","children":[]},{"name":"体液调节与神经调节的协调——水盐平衡调节","children":[]},{"name":"“对照法”探究动物激素的功能","children":[]},{"name":"体液调节与神经调节的协调——其他生命活动调节","children":[]}]},{"name":"激素的应用和过度使用的危害","children":[]}]},{"name":"免疫调节","children":[{"name":"免疫系统的组成和功能","children":[{"name":"免疫系统的组成","children":[]},{"name":"免疫系统的功能","children":[]}]},{"name":"特异性免疫","children":[{"name":"体液免疫","children":[]},{"name":"细胞免疫","children":[]},{"name":"体液免疫和细胞免疫的协调配合","children":[]}]},{"name":"免疫失调和免疫学应用","children":[{"name":"免疫失调","children":[]},{"name":"艾滋病的传染与预防","children":[]},{"name":"免疫学的应用","children":[]}]}]}]},{"name":"植物生命活动的调节","children":[{"name":"植物生长素","children":[{"name":"植物激素的概念和作用","children":[]},{"name":"植物生长素的发现过程","children":[]},{"name":"生长素的产生、分布和运输情况","children":[]},{"name":"生长素的作用","children":[]}]},{"name":"其他植物激素","children":[{"name":"其他植物激素的种类和作用","children":[]},{"name":"植物激素间的相互作用","children":[]}]},{"name":"植物生长调节剂的应用","children":[{"name":"植物生长调节剂的类型和作用","children":[]},{"name":"探究植物生长调节剂的应用","children":[]}]},{"name":"环境因素参与调节植物生命活动","children":[]}]}]},{"name":"生物与环境","children":[{"name":"种群及其动态","children":[{"name":"种群的数量特征","children":[{"name":"种群的数量特征","children":[]},{"name":"估算种群密度的方法","children":[]},{"name":"用样方法调查种群密度","children":[]}]},{"name":"种群数量变化","children":[{"name":"种群数量的变化曲线","children":[]},{"name":"环境容纳量","children":[]},{"name":"探究培养液中酵母菌种群数量的动态变化","children":[]},{"name":"生物因素和非生物因素对种群数量变化的影响","children":[]}]}]},{"name":"群落及其演替","children":[{"name":"群落的结构","children":[{"name":"群落的概念和物种组成","children":[]},{"name":"群落中生物的种间关系","children":[]},{"name":"群落的空间结构","children":[]},{"name":"群落的季节性和生态位","children":[]},{"name":"土壤中动物类群丰富度的研究","children":[]},{"name":"立体农业","children":[]}]},{"name":"群落的主要类型及群落演替","children":[{"name":"群落的主要类型","children":[]},{"name":"群落演替的类型","children":[]},{"name":"人类活动对群落演替的影响","children":[]}]}]},{"name":"生态系统及其稳定性","children":[{"name":"生态系统的结构","children":[{"name":"生态系统的概念","children":[]},{"name":"生态系统的组成成分","children":[]},{"name":"生态系统的营养结构","children":[{"name":"食物链与食物网","children":[]},{"name":"食物网中生物数量的动态变化","children":[]}]}]},{"name":"生态系统的能量流动","children":[{"name":"能量流动的概念和过程","children":[]},{"name":"能量流动的特点及相关计算","children":[]},{"name":"生态金字塔","children":[]},{"name":"研究能量流动实践意义","children":[]}]},{"name":"生态系统的物质循坏","children":[{"name":"碳循环过程与温室效应","children":[]},{"name":"物质循环","children":[]},{"name":"生物富集","children":[]},{"name":"探究土壤中微生物的分解作用","children":[]}]},{"name":"生态系统的信息传递","children":[{"name":"信息的种类、特点及其在生态系统中的作用","children":[]},{"name":"信息传递在农业生产中的应用","children":[]}]},{"name":"生态系统的稳定性","children":[{"name":"生态系统稳定性的概念和类型","children":[]},{"name":"生态系统的反馈调节","children":[]},{"name":"提高生态系统的稳定性","children":[]},{"name":"生态缸的制作与观察","children":[]}]}]},{"name":"人与环境","children":[{"name":"人类活动对生态环境的影响","children":[{"name":"人口增长与生态足迹","children":[]},{"name":"全球性生态环境问题","children":[]}]},{"name":"生物多样性及保护","children":[{"name":"生物多样性的内容和价值","children":[]},{"name":"生物多样性丧失的原因及保护措施","children":[]}]},{"name":"生态工程","children":[{"name":"生态工程的概念及其目标","children":[]},{"name":"生态工程所遵循的基本原理","children":[]},{"name":"生态工程的实例和发展前景","children":[]}]}]}]},{"name":"生物技术与工程","children":[{"name":"发酵工程","children":[{"name":"传统发酵技术的应用","children":[{"name":"发酵与传统发酵技术","children":[]},{"name":"发酵的原理与应用","children":[{"name":"制作泡菜","children":[]},{"name":"果酒、果醋的制作","children":[]}]}]},{"name":"微生物的培养技术及应用","children":[{"name":"培养基的配制","children":[]},{"name":"无菌技术 常用的消毒和灭菌方法","children":[]},{"name":"微生物的纯培养","children":[]},{"name":"微生物的选择培养和计数","children":[{"name":"选择培养基","children":[]},{"name":"微生物的选择培养（稀释涂布平板法）","children":[]},{"name":"微生物的数量测定","children":[]}]}]},{"name":"发酵工程及应用","children":[{"name":"发酵工程的基本环节","children":[]},{"name":"发酵工程在食品、医药、农牧业等工业上的应用","children":[]}]}]},{"name":"细胞工程","children":[{"name":"细胞工程概述","children":[{"name":"细胞工程的发展与原理","children":[{"name":"细胞工程的概念和发展历程","children":[]},{"name":"细胞工程的原理——细胞的全能性","children":[]}]}]},{"name":"植物细胞工程","children":[{"name":"植物细胞工程的基本技术","children":[{"name":"植物的组织培养","children":[]},{"name":"植物体细胞杂交技术及应用","children":[]},{"name":"菊花的组织培养","children":[]}]},{"name":"植物细胞工程的应用","children":[{"name":"植物快速繁殖的新途径","children":[]},{"name":"作物新品种的培育","children":[]},{"name":"细胞产物的工厂化生产","children":[]}]}]},{"name":"动物细胞工程","children":[{"name":"动物细胞培养","children":[{"name":"动物细胞培养的条件与过程","children":[]},{"name":"干细胞的培养及其应用","children":[]}]},{"name":"动物细胞融合和单克隆抗体的制备","children":[{"name":"动物细胞融合技术","children":[]},{"name":"单克隆抗体及其应用","children":[]}]},{"name":"动物细胞核移植技术与克隆动物","children":[{"name":"动物细胞核移植技术","children":[]},{"name":"体细胞核移植技术的应用前景及存在的问题","children":[]},{"name":"动物体细胞克隆","children":[]}]}]},{"name":"胚胎工程","children":[{"name":"胚胎工程的理论基础","children":[{"name":"胚胎工程的概念","children":[]},{"name":"体内受精过程","children":[]},{"name":"胚胎的早期发育","children":[]}]},{"name":"胚胎工程技术及应用","children":[{"name":"体外受精和胚胎移植","children":[]},{"name":"胚胎分割技术","children":[]}]}]}]},{"name":"基因工程","children":[{"name":"基因工程概述","children":[{"name":"基因工程的发展与原理","children":[{"name":"基因工程的概念与发展历程","children":[]},{"name":"基因工程的原理","children":[]}]}]},{"name":"重组DNA技术的基本工具","children":[{"name":"限制性内切核酸酶","children":[]},{"name":"DNA连接酶","children":[]},{"name":"基因进入受体细胞的载体","children":[]},{"name":"DNA的粗提取与鉴定","children":[]}]},{"name":"基因工程的基本操作程序","children":[{"name":"目的基因的筛选与获取","children":[]},{"name":"基因表达载体的构建","children":[]},{"name":"将目的基因导入受体细胞","children":[]},{"name":"目的基因的检测与测定","children":[]},{"name":"基因工程的操作过程综合","children":[]},{"name":"DNA片段的扩增与电泳鉴定","children":[]}]},{"name":"基因工程的应用","children":[{"name":"基因工程在农牧、医疗、食品等方面的应用","children":[]}]},{"name":"蛋白质工程","children":[{"name":"蛋白质工程的概念及缘起","children":[]},{"name":"蛋白质工程基本原理","children":[]},{"name":"蛋白质工程的应用","children":[]}]}]},{"name":"生物技术的安全性和伦理问题","children":[{"name":"转基因食品的安全性","children":[]},{"name":"生物技术引发的伦理问题","children":[]},{"name":"生物武器对人类的威胁","children":[]}]}]}], BOOKS=["分子与细胞", "遗传与进化", "稳态与调节", "生物与环境", "生物技术与工程"];
      var SVG_NS="http://www.w3.org/2000/svg";
      var svg=document.getElementById("bio-tree-map"), empty=document.getElementById("bio-tree-empty");
      var searchBox=document.getElementById("bio-tree-search"), stat=document.getElementById("bio-tree-stat");
      var root={name:"高中生物知识树",children:RAW};
      var all=[], uid=0;
      function prep(n,parent,depth,book){
        n.id="n"+(uid++); n.parent=parent; n.depth=depth; n.book=book;
        all.push(n);
        var kids=n.children||[];
        for(var i=0;i<kids.length;i++) prep(kids[i],n,depth+1,depth===0?i:book);
      }
      prep(root,null,0,-1);
      root.expanded=true;
      for(var i=0;i<root.children.length;i++) root.children[i].expanded=true;
      function descCount(n){
        if(!n.children||!n.children.length) return 0;
        var c=0; for(var i=0;i<n.children.length;i++) c+=1+descCount(n.children[i]); return c;
      }
      var desc=all.map(descCount);

      var ctx=document.createElement("canvas").getContext("2d");
      var H=32, HALF=H/2, ROW=40, GAP=92, PAD=16, BADGE_W=26;
      function hasBadge(n){ return !!(n.children&&n.children.length&&!n.expanded); }
      function measure(n,s){ ctx.font=(n===root?"700 14px":"13px")+' "LXGW WenKai Screen", sans-serif'; return ctx.measureText(s).width; }
      function fitText(n){
        var max=344-(hasBadge(n)?BADGE_W:0), s=n.name;
        if(measure(n,s)<=max) return s;
        var out=s;
        while(out.length>2 && measure(n,out+"…")>max) out=out.slice(0,-1);
        return out+"…";
      }
      function nodeWidth(n){ return Math.ceil(measure(n,fitText(n)))+PAD*2+(hasBadge(n)?BADGE_W:0); }

      var state={k:1,tx:0,ty:0,vx:0,vy:0,pos:null,width:0,height:0,query:"",matches:[],matchIdx:0};
      var animToken=0, inertiaRAF=null, suppressClick=false, growToken=0, collapseAnim=null;
      state.renderInfo={nodes:new Map(),links:new Map()};

      function layout(){
        var leaf=0, pos=new Map();
        function walk(n,depth){
          var kids=(n.expanded&&n.children)?n.children:[];
          var y;
          if(!kids.length){ y=leaf*ROW; leaf++; }
          else { var ys=[]; for(var i=0;i<kids.length;i++) ys.push(walk(kids[i],depth+1)); y=(ys[0]+ys[ys.length-1])/2; }
          pos.set(n.id,{n:n,x:0,y:y,w:nodeWidth(n),depth:depth});
          return y;
        }
        walk(root,0);
        var byDepth=[];
        pos.forEach(function(p){ byDepth[p.depth]=Math.max(byDepth[p.depth]||0,p.w); });
        var xs=[], acc=0;
        for(var d=0;d<byDepth.length;d++){ xs[d]=acc; acc+=(byDepth[d]||0)+GAP; }
        pos.forEach(function(p){ p.x=xs[p.depth]; });
        state.pos=pos; state.width=acc; state.height=Math.max(ROW,leaf*ROW);
      }
      function el(tag,attrs,text){
        var e=document.createElementNS(SVG_NS,tag);
        for(var k in attrs) e.setAttribute(k,attrs[k]);
        if(text!==undefined) e.textContent=text;
        return e;
      }
      function cls(n){ return n===root?"root":"bk"+(n.book>=0?n.book%5:0); }
      function clearOpacity(e){ if(e.style) e.style.opacity=""; }
      function setOpacity(e,v){ if(e.style) e.style.opacity=String(v); else e.setAttribute("opacity",v); }
      function linkLength(path,x1,y1,x2,y2){
        if(typeof path.getTotalLength==="function"){ try{ return Math.max(1,path.getTotalLength()); }catch(e){} }
        return Math.max(1,Math.hypot(x2-x1,y2-y1)*1.08+Math.abs(y2-y1)*.12);
      }
      function render(growFrom){
        growToken++;
        layout();
        while(svg.firstChild) svg.removeChild(svg.firstChild);
        var vp=el("g",{id:"bio-tree-viewport"});
        var q=state.query, visible=[], info={nodes:new Map(),links:new Map()}, growItems=[];
        var newSet=new Set(), depth0=growFrom?growFrom.depth:0;
        if(growFrom){
          var stack=[growFrom];
          while(stack.length){
            var cur=stack.pop();
            if(!cur.expanded||!cur.children) continue;
            for(var s=0;s<cur.children.length;s++){
              var c=cur.children[s];
              if(state.pos.has(c.id)){ newSet.add(c.id); stack.push(c); }
            }
          }
        }
        state.pos.forEach(function(p){ visible.push(p); });
        // links
        visible.forEach(function(p){
          var n=p.n; if(n===root) return;
          var pp=state.pos.get(n.parent.id); if(!pp) return;
          var x1=pp.x+pp.w, y1=pp.y, x2=p.x, y2=p.y, dx=(x2-x1)*.55;
          var path=el("path",{d:"M"+x1+","+y1+" C"+(x1+dx)+","+y1+" "+(x2-dx)+","+y2+" "+x2+","+y2,class:"link "+cls(n)});
          var L=linkLength(path,x1,y1,x2,y2);
          info.links.set(n.id,{path:path,L:L});
          if(newSet.has(n.id)){
            path.setAttribute("stroke-dasharray",L);
            path.setAttribute("stroke-dashoffset",L);
            setOpacity(path,0);
            growItems.push({type:"link",path:path,L:L,delay:(n.depth-depth0-1)*55+(n.parent.children.indexOf(n)%6)*12});
          }
          vp.appendChild(path);
        });
        // nodes
        var hits=new Set();
        if(q) all.forEach(function(n){ if(n.name.toLowerCase().indexOf(q)>=0) hits.add(n.id); });
        visible.forEach(function(p){
          var n=p.n, c=cls(n), g=el("g",{class:"map-node "+c+(hits.has(n.id)?" hit":"")+(q&&!hits.has(n.id)?" dim":"")});
          var fromP=state.pos.get(n.parent?n.parent.id:"");
          var fresh=newSet.has(n.id)&&fromP;
          g.setAttribute("transform","translate("+(fresh?fromP.x:p.x)+","+((fresh?fromP.y:p.y)-HALF)+")");
          var body=el("g",{class:"node-body"});
          var title=el("title",{},n.name+(n.children&&n.children.length?"（"+desc[all.indexOf(n)]+" 个知识点）":""));
          body.appendChild(title);
          body.appendChild(el("rect",{x:0,y:0,width:p.w,height:H,rx:H/2}));
          var label=el("text",{x:PAD,y:HALF,class:"node-label","dominant-baseline":"middle"},fitText(n));
          if(n===root) label.setAttribute("font-size","14");
          body.appendChild(label);
          if(hasBadge(n)){
            body.appendChild(el("text",{x:p.w-12,y:HALF,class:"badge","text-anchor":"end"},String(desc[all.indexOf(n)])));
          }
          if(fresh){
            body.setAttribute("transform","translate(0,"+HALF+") scale(.25) translate(0,"+(-HALF)+")");
            setOpacity(g,0);
            growItems.push({type:"node",g:g,body:body,fx:p.x,fy:p.y-HALF,sx:fromP.x,sy:fromP.y-HALF,
              delay:(n.depth-depth0-1)*55+(n.parent.children.indexOf(n)%6)*12});
          }
          info.nodes.set(n.id,{g:g,body:body,x:p.x,y:p.y-HALF});
          (function(node){ g.addEventListener("click",function(e){
            e.stopPropagation();
            if(suppressClick){ suppressClick=false; return; }
            toggle(node);
          }); })(n);
          g.appendChild(body);
          vp.appendChild(g);
        });
        svg.appendChild(vp);
        state.renderInfo=info;
        applyTransform();
        var shown=0; visible.forEach(function(p){ if(p.n.children&&p.n.children.length&&p.n.expanded) shown++; });
        stat.textContent="已展开 "+shown+" / "+(all.length-283)+" 个分支 · 可见 "+visible.length+" 个节点";
        empty.style.display=(q&&hits.size===0)?"block":"none";
        return growItems;
      }
      function applyTransform(){
        var vp=document.getElementById("bio-tree-viewport");
        if(vp) vp.setAttribute("transform","translate("+state.tx+","+state.ty+") scale("+state.k+")");
      }
      function stopMotion(){
        animToken++;
        if(inertiaRAF){ cancelAnimationFrame(inertiaRAF); inertiaRAF=null; }
        state.vx=0; state.vy=0;
      }
      function animateTo(k,tx,ty){
        stopMotion();
        var token=animToken, k0=state.k, tx0=state.tx, ty0=state.ty, start=null, dur=420;
        function step(ts){
          if(token!==animToken) return;
          if(start===null) start=ts;
          var t=Math.min(1,(ts-start)/dur), e=1-Math.pow(1-t,3);
          state.k=k0+(k-k0)*e; state.tx=tx0+(tx-tx0)*e; state.ty=ty0+(ty-ty0)*e;
          applyTransform();
          if(t<1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      }
      function fitView(animate){
        var r=svg.getBoundingClientRect();
        if(!r.width||!r.height) return;
        var k=Math.max(.06,Math.min((r.width-100)/state.width,(r.height-100)/state.height,1.15));
        var tx=(r.width-state.width*k)/2, ty=(r.height-state.height*k)/2;
        if(animate){ animateTo(k,tx,ty); }
        else { stopMotion(); state.k=k; state.tx=tx; state.ty=ty; applyTransform(); }
      }
      function focusNode(n,expandFit){
        if(!state.pos.has(n.id)) return;
        var r=svg.getBoundingClientRect(); if(!r.width||!r.height) return;
        var p=state.pos.get(n.id);
        if(expandFit){
          var minX=p.x,maxX=p.x+p.w,minY=p.y,maxY=p.y, stack=[n];
          while(stack.length){
            var cur=stack.pop();
            if(!cur.expanded||!cur.children) continue;
            for(var i=0;i<cur.children.length;i++){
              var c=cur.children[i]; if(!state.pos.has(c.id)) continue;
              var cp=state.pos.get(c.id);
              minX=Math.min(minX,cp.x); maxX=Math.max(maxX,cp.x+cp.w);
              minY=Math.min(minY,cp.y); maxY=Math.max(maxY,cp.y);
              stack.push(c);
            }
          }
          var w=Math.max(1,maxX-minX), h=Math.max(1,maxY-minY);
          var k=Math.max(.08,Math.min((r.width-140)/w,(r.height-140)/h,1.25));
          animateTo(k,r.width/2-(minX+maxX)/2*k,r.height/2-(minY+maxY)/2*k);
        } else {
          var k2=Math.max(.4,Math.min(state.k,1.4));
          animateTo(k2,r.width/2-(p.x+p.w/2)*k2,r.height/2-p.y*k2);
        }
      }
      function focusMatch(i){
        var list=state.matches; if(!list||!list.length) return;
        state.matchIdx=(i+list.length)%list.length;
        var n=list[state.matchIdx]; if(!state.pos.has(n.id)) return;
        var p=state.pos.get(n.id), r=svg.getBoundingClientRect();
        if(!r.width||!r.height) return;
        var k=Math.max(state.k,.9);
        animateTo(k,r.width/2-(p.x+p.w/2)*k,r.height/2-p.y*k);
      }
      function collectVisible(n,out){
        if(!n.children||!n.expanded) return;
        for(var i=0;i<n.children.length;i++){
          var c=n.children[i];
          if(state.pos.has(c.id)){ out.push(c); collectVisible(c,out); }
        }
      }
      function animateGrowth(items,reverse,done){
        if(!items||!items.length){ if(done) done(); return; }
        var token=++growToken, start=null, dur=reverse?190:300, spread=0;
        for(var i=0;i<items.length;i++) spread=Math.max(spread,items[i].delay||0);
        function step(ts){
          if(token!==growToken) return;
          if(start===null) start=ts;
          var t=ts-start, active=false;
          for(var i=0;i<items.length;i++){
            var it=items[i], raw=(t-(it.delay||0))/dur;
            var p=Math.max(0,Math.min(1,isNaN(raw)?0:raw));
            if(p<1) active=true;
            var e=reverse?p*p:1-Math.pow(1-p,3);
            if(it.type==="node"){
              it.g.setAttribute("transform","translate("+(it.sx+(it.fx-it.sx)*e)+","+(it.sy+(it.fy-it.sy)*e)+")");
              var s=reverse?1-.75*e:.25+.75*e;
              it.body.setAttribute("transform","translate(0,"+HALF+") scale("+s+") translate(0,"+(-HALF)+")");
              setOpacity(it.g,reverse?1-e:e);
            } else {
              it.path.setAttribute("stroke-dashoffset",it.L*(reverse?e:1-e));
              setOpacity(it.path,reverse?1-e:e);
            }
          }
          if(active) requestAnimationFrame(step);
          else {
            items.forEach(function(it){ clearOpacity(it.path||it.g); });
            if(done) done();
          }
        }
        requestAnimationFrame(step);
      }
      function toggle(n){
        if(!n.children||!n.children.length) return;
        if(collapseAnim){ var prev=collapseAnim; collapseAnim=null; prev(); }
        if(n.expanded){
          var removed=[]; collectVisible(n,removed);
          if(removed.length){
            var origin=state.pos.get(n.id), items=[];
            removed.forEach(function(c,idx){
              var ni=state.renderInfo.nodes.get(c.id); if(!ni) return;
              var pp=state.pos.get(c.parent.id)||origin, d=(idx%8)*7;
              items.push({type:"node",g:ni.g,body:ni.body,sx:ni.x,sy:ni.y,fx:pp.x,fy:pp.y-HALF,delay:d});
              var li=state.renderInfo.links.get(c.id);
              if(li){
                li.path.setAttribute("stroke-dasharray",li.L); li.path.setAttribute("stroke-dashoffset",0);
                items.push({type:"link",path:li.path,L:li.L,delay:d});
              }
            });
            collapseAnim=function(){ collapseAnim=null; n.expanded=false; render(); focusNode(n,false); };
            animateGrowth(items,true,collapseAnim);
          } else { n.expanded=false; render(); focusNode(n,false); }
        } else {
          n.expanded=true;
          var grown=render(n);
          animateGrowth(grown,false);
          focusNode(n,true);
        }
      }
      function zoomAt(mx,my,factor){
        var k2=Math.max(.06,Math.min(4,state.k*factor));
        state.tx=mx-(mx-state.tx)*(k2/state.k);
        state.ty=my-(my-state.ty)*(k2/state.k);
        state.k=k2; applyTransform();
      }
      function startInertia(){
        if(inertiaRAF) cancelAnimationFrame(inertiaRAF);
        var last=performance.now();
        function step(now){
          var dt=Math.min(40,now-last)/16.67; last=now;
          state.tx+=state.vx*dt; state.ty+=state.vy*dt;
          var decay=Math.pow(.9,dt); state.vx*=decay; state.vy*=decay;
          applyTransform();
          if(Math.abs(state.vx)>.3||Math.abs(state.vy)>.3) inertiaRAF=requestAnimationFrame(step);
          else { state.vx=0; state.vy=0; inertiaRAF=null; }
        }
        if(Math.abs(state.vx)>1.2||Math.abs(state.vy)>1.2) inertiaRAF=requestAnimationFrame(step);
        else { state.vx=0; state.vy=0; }
      }
      // 触控板：双指滚动=平移，捏合=缩放；鼠标滚轮=缩放，Shift+滚轮=横向平移
      svg.addEventListener("wheel",function(e){
        e.preventDefault(); stopMotion();
        var r=svg.getBoundingClientRect();
        var mx=e.clientX-r.left, my=e.clientY-r.top;
        var mouseWheel=e.deltaMode!==0||(Math.abs(e.deltaY)>60&&Math.abs(e.deltaX)<1);
        if(e.ctrlKey||e.metaKey||mouseWheel){
          var unit=e.deltaMode===1?16:(e.deltaMode===2?r.height:1);
          var factor=Math.max(.5,Math.min(2,Math.exp(-e.deltaY*unit*.01)));
          zoomAt(mx,my,factor);
        } else {
          var dx=-e.deltaX, dy=-e.deltaY;
          state.tx+=dx; state.ty+=dy;
          state.vx=state.vx*.5+dx*.5; state.vy=state.vy*.5+dy*.5;
          applyTransform(); startInertia();
        }
      },{passive:false});

      var pointers=new Map(), prevPinch=null, moved=false;
      function pinch(){
        var it=pointers.values(), a=it.next().value, b=it.next().value;
        if(!a||!b) return null;
        return {d:Math.hypot(a.x-b.x,a.y-b.y),mx:(a.x+b.x)/2,my:(a.y+b.y)/2};
      }
      function capture(id,p){
        svg.classList.add("dragging");
        if(p.captured) return;
        try{ svg.setPointerCapture(id); p.captured=true; }catch(err){}
      }
      svg.addEventListener("pointerdown",function(e){
        stopMotion();
        pointers.set(e.pointerId,{x:e.clientX,y:e.clientY,ox:e.clientX,oy:e.clientY,captured:false});
        if(pointers.size===1){ moved=false; prevPinch=null; suppressClick=false; }
        else {
          moved=true; suppressClick=true; prevPinch=pinch();
          pointers.forEach(function(p,id){ capture(id,p); });
        }
        // 注意：单指按下时不做 pointer capture，否则 click 会被重定向到 svg，节点点击失效
      });
      svg.addEventListener("pointermove",function(e){
        if(!pointers.has(e.pointerId)) return;
        var p=pointers.get(e.pointerId);
        var dx=e.clientX-p.x, dy=e.clientY-p.y;
        p.x=e.clientX; p.y=e.clientY;
        if(pointers.size>=2){
          capture(e.pointerId,p);
          var cur=pinch();
          if(cur&&prevPinch){
            var r=svg.getBoundingClientRect();
            zoomAt(cur.mx-r.left,cur.my-r.top,Math.max(.5,Math.min(2,cur.d/Math.max(1,prevPinch.d))));
            state.tx+=cur.mx-prevPinch.mx; state.ty+=cur.my-prevPinch.my;
            applyTransform();
          }
          prevPinch=cur; state.vx=0; state.vy=0;
          return;
        }
        if(Math.hypot(e.clientX-p.ox,e.clientY-p.oy)>6){
          if(!moved){ moved=true; suppressClick=true; }
          capture(e.pointerId,p);
          state.tx+=dx; state.ty+=dy;
          state.vx=state.vx*.6+dx*.4; state.vy=state.vy*.6+dy*.4;
          applyTransform();
        }
      });
      function endPointer(e){
        if(!pointers.has(e.pointerId)) return;
        var p=pointers.get(e.pointerId);
        if(p&&p.captured){ try{ svg.releasePointerCapture(e.pointerId); }catch(err){} }
        pointers.delete(e.pointerId);
        if(pointers.size<2) prevPinch=null;
        if(pointers.size===0){ svg.classList.remove("dragging"); if(moved) startInertia(); }
      }
      svg.addEventListener("pointerup",endPointer);
      svg.addEventListener("pointercancel",endPointer);

      function setQuery(q){
        state.query=q.trim().toLowerCase();
        state.matches=[]; state.matchIdx=0;
        if(state.query){
          all.forEach(function(n){
            if(n.name.toLowerCase().indexOf(state.query)>=0){
              state.matches.push(n);
              var p=n.parent; while(p){ p.expanded=true; p=p.parent; }
            }
          });
        }
        render();
        if(state.query) focusMatch(0);
      }
      searchBox.addEventListener("input",function(){ setQuery(searchBox.value); });
      searchBox.addEventListener("keydown",function(e){
        if(e.key==="Enter"){ e.preventDefault(); focusMatch(state.matchIdx+1); }
      });
      document.addEventListener("keydown",function(e){
        if(e.key==="Escape"&&document.activeElement===searchBox){ searchBox.value=""; setQuery(""); searchBox.blur(); }
      });

      var legend=document.getElementById("bio-tree-legend");
      BOOKS.forEach(function(name,i){ var s=document.createElement("span"); s.style.setProperty("--c","var(--bk"+i+")"); s.textContent=name; legend.appendChild(s); });


      render();
      window.addEventListener("resize",function(){ if(state.query) focusMatch(state.matchIdx); else fitView(false); });
      requestAnimationFrame(function(){ fitView(false); });
    })();

  }
  // Material for MkDocs 的 instant navigation：页面切换后重新初始化
  if(window.document$){ try{ window.document$.subscribe(boot); }catch(e){} }
  if(document.readyState==="loading") document.addEventListener("DOMContentLoaded",boot);
  else boot();
})();

</script>
<!-- BIO_TREE_END -->
