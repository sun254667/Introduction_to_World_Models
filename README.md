<div align=center>
<img src="assets/wm_logo.png" >
</div>

**Introduction to World Models**

一套面向本科生、研究生和研究者的世界模型开源书稿：先划清“世界模型”一词的多种用法，再沿基础、模型、系统、评测与部署四个单元，把定义、方法、系统落地和评测证据串成一条可以对照阅读的路径。

当前版本：`1.0`（2026）  
作者：孙源良、吕凤毛、方政儒等  
适用对象：本科生、研究生及研究者  
页数：319 页

> 阅读用 PDF：[`output/世界模型导论.pdf`](output/世界模型导论.pdf)  
> 本地重新编译：`bash compile.sh`  
> `output/` 中的 PDF 来自重组前同文稿的一次完整编译；改章节后请重新运行 `compile.sh`。

---

## 项目定位

“世界模型”同时出现在认知科学、强化学习、视频生成、三维几何、机器人控制和自动驾驶里，但各自指的对象并不相同。初学者面对论文、技术报告和产品演示时，常常很难判断：这项工作预测的是什么，动作从哪里进入，评测看的是画面是否逼真，还是决策是否因此变好。

本书把这些路线放进同一张概念地图。主线是**服务于规划与决策的环境动力学模型**：学习环境状态表示与动力学，在内部预测动作后果，并支持规划或决策。视频生成、三维与四维几何、代码世界模型和语言世界模型作为并列路线讨论，用来对照，也用来划清边界。

贯穿全书的两条工具是：

- **六轴分类框架**：功能轴、表示轴、决策耦合轴、交互轴、时间轴、领域轴，用来给一篇论文定位。
- **L0--L7 评测阶梯**：从视觉合理性走到策略优化。L4（动作条件化）是分水岭。预测得准，不等于决策得好。

配套论文、代码和数据集列表维护在 [Awesome World Models](https://github.com/sun254667/awesome-world-models)。

---

## 新手入门

世界模型路线多、名词杂。建议按下面三步推进，边读边定位论文：

1. **先建概念地图**  
   读第1章，弄清世界模型是什么、不是什么、四组件与想象回路、六轴分类，以及本书主线与边界。也可以先看本文的[内容大纲](#内容大纲)和[阅读路径](#阅读路径)。

2. **带着问题补底座**  
   需要公式和推断工具时读第2章；观测来自多种传感器时读第3章。第2章覆盖 POMDP、模型偏差、ELBO、信息论、MPC 与因果干预，是后续模型章节的共同语言。

3. **按任务进入模型与系统**  
   关心策略学习，读第4、6、7章；关心视频与交互生成，读第5、9章；关心几何与机器人，读第8、10章；关心驾驶与多智能体，读第11、12章。最后用第13章检查一项工作报告的是哪一级证据。

读完核心章节后，应能自己回答三个问题：这项工作维护什么状态，如何响应动作，失败时该看哪一类指标。

---

## 阅读路径

建议按章节顺序阅读。时间有限时，可先走核心路径，再按兴趣进入选读路径。

| 路径 | 章节 | 适合什么时候走 |
| :--- | :--- | :--- |
| **核心路径** | 第1、2、3、4、6、13章 | 先建立定义、数学工具、多模态输入、潜态动力学、表征预测和评测立场 |
| **选读路径** | 第5、7、8、9、10、11、12章 | 核心路径读完后，按视频生成、长序列、几何、代码世界、具身、驾驶、多智能体选读 |
| **全书顺序** | 第1--13章 | 按“问题—解决—新问题”的链条完整阅读 |

不同读者可以按下面的入口进入：

| 读者 | 建议前置知识 | 推荐路径 |
| :--- | :--- | :--- |
| 本科生入门 | 概率、线性代数、基础强化学习 | 第1、2、3、4章，以及第13章前四节 |
| 硕博科研入门 | 概率图模型、变分推断、强化学习 | 第1--8章、第13章，按方向选第9--12章 |
| 机器人工程从业者 | 控制基础、模仿学习 | 第1、2、3、4、8、9、10、11、12、13章 |
| 认知科学交叉读者 | 认知科学、心理学实验 | 第1.4、1.5节，第6、12、13章；技术细节可后补 |

**数学前置自测。** 若不确定是否具备第2章所需基础，可用以下五问自测：能否写出贝叶斯公式并解释先验、似然、后验？能否写出 MDP 五元组并说明马尔可夫性？能否从对数边缘似然推导 ELBO？能否解释 KL 散度非负性？能否描述 MPC 的滚动时域流程？若有三问以上不确定，建议先读第2章。

---

## 内容大纲

全书共四个单元、十三章。每一章解决上一节点留下的问题，同时引出下一章要处理的新问题。

| 单元 | 适合什么时候看 | 核心内容 | 入口 |
| :--- | :--- | :--- | :--- |
| **基础单元** | 刚入门，先建地图和共同语言 | 定义与边界、数学基础、多模态输入如何进入统一世界状态 | [第1章](docs/01-foundations/ch01-intro.tex) |
| **模型单元** | 比较不同状态表示和预测路线 | 潜在状态、视频生成、JEPA、状态空间模型、3D/4D 几何、代码世界模型 | [第4章](docs/02-models/ch04-latent.tex) |
| **系统单元** | 把模型放进机器人和驾驶系统 | 具身基础模型与 WAM、自动驾驶世界模型、多智能体共享未来 | [第10章](docs/03-systems/ch10-embodied.tex) |
| **评测与部署单元** | 判断一项工作报告的是哪类证据 | L0--L7 阶梯、闭环评测、部署约束、通用世界模型路线与治理 | [第13章](docs/04-evaluation/ch13-eval.tex) |

### 第一单元 基础

| 章 | 要回答的问题 | 主要内容 | 源文件 |
| :--- | :--- | :--- | :--- |
| 第1章 世界模型简介 | 世界模型是什么，本书讨论哪一类 | 直观定义、四组件与想象回路、七类用法、六轴分类、发展脉络、阅读指南 | [`ch01-intro.tex`](docs/01-foundations/ch01-intro.tex) |
| 第2章 世界模型的数学基础 | 后续章节共用哪些最小工具 | 概率论、POMDP、模型偏差与模型利用、ELBO、信息论、MPC、因果干预、策略优化 | [`ch02-math.tex`](docs/01-foundations/ch02-math.tex) |
| 第3章 多模态输入与全模态世界模型 | 观测从哪里进来，状态定义在哪一层 | 单模态、拼接与统一原生状态；对齐与缺失模态；Puffin-World、WorldLatent、Cosmos 3；触觉 | [`ch03-multimodal.tex`](docs/01-foundations/ch03-multimodal.tex) |

### 第二单元 模型

| 章 | 要回答的问题 | 主要内容 | 源文件 |
| :--- | :--- | :--- | :--- |
| 第4章 经典潜在状态世界模型 | 如何把高维观测压成可滚动的潜态 | V-M-C、RSSM、Dreamer 系列、在线规划与策略学习、对象中心与层次化扩展 | [`ch04-latent.tex`](docs/02-models/ch04-latent.tex) |
| 第5章 视频生成世界模型 | 没有动作标签的视频数据能走多远 | 自回归与扩散、时空表征、动作条件化、Sora、Genie、交互式世界模型、物理边界 | [`ch05-video.tex`](docs/02-models/ch05-video.tex) |
| 第6章 JEPA 与表征空间预测 | 不重建像素，能否预测对决策有用的未来 | JEPA 范式、图像与视频 JEPA、动作条件 JEPA、变分 JEPA、与生成式路线对照 | [`ch06-jepa.tex`](docs/02-models/ch06-jepa.tex) |
| 第7章 状态空间模型与高效序列建模 | 长序列如何以较低代价滚动 | SSM 基础、S4、Mamba、RWKV、SSM 作为世界模型、与 JEPA / Transformer 的融合 | [`ch07-ssm.tex`](docs/02-models/ch07-ssm.tex) |
| 第8章 3D/4D 与几何世界模型 | 如何维护显式的三维和四维场景状态 | 几何定位、3D 表征、动态 4D、结构化与统一表示、几何评测接口 | [`ch08-geometry.tex`](docs/02-models/ch08-geometry.tex) |
| 第9章 代码世界模型 | 规则、几何或物理仿真何时交给程序 | 代码的六类职责、代码—代理表示—渲染三层架构、代表系统、与视频路线的分工 | [`ch09-code.tex`](docs/02-models/ch09-code.tex) |

### 第三单元 系统

| 章 | 要回答的问题 | 主要内容 | 源文件 |
| :--- | :--- | :--- | :--- |
| 第10章 具身基础模型 | 世界模型在机器人系统里扮演什么角色 | 数据合成引擎、环境代理、机器人大脑；VLA 演进；WAM；训练与评测 | [`ch10-embodied.tex`](docs/03-systems/ch10-embodied.tex) |
| 第11章 自动驾驶世界模型 | 驾驶场景如何生成、交互并闭环评测 | 设计轴、场景生成、GAIA 系列、鲁棒性、闭环仿真、决策对齐、WAM/WAIM | [`ch11-driving.tex`](docs/03-systems/ch11-driving.tex) |
| 第12章 多智能体世界模型 | 多个决策者如何共享同一个未来 | 联合信念、共享与分散世界模型、多视角视频、意图对齐、驾驶共享状态、规范检查 | [`ch12-multiagent.tex`](docs/03-systems/ch12-multiagent.tex) |

### 第四单元 评测与部署

| 章 | 要回答的问题 | 主要内容 | 源文件 |
| :--- | :--- | :--- | :--- |
| 第13章 评测、部署与展望 | 怎样判断模型对决策真的有用，以及如何部署 | 四类评测困难、L0--L7、五维能力框架、闭环评测、边缘部署、测试时适应、通用世界模型路线、安全与治理 | [`ch13-eval.tex`](docs/04-evaluation/ch13-eval.tex) |

前言、致谢和全书符号表见 [`docs/00-frontmatter/`](docs/00-frontmatter/)。更细的文件对照见 [`docs/README.md`](docs/README.md)。

---

## 全书问题链

本书按问题链组织，章节顺序服从“上一章留下的问题，由下一章接着处理”：

1. 直接策略学习数据昂贵、试错危险，因此先学环境模型，在模型中想象。
2. 观测来自多种传感器，需要多模态对齐与统一世界状态（第3章）。
3. 高维观测的状态空间太大，需要潜态表征（第4、6章）。
4. 模型有偏差，长时滚动会累积误差，需要短视规划、KL 平衡和重放修正（第2、4章）。
5. 无动作视频数据多、动作标签少，于是出现生成式和潜在动作世界模型（第5章）。
6. 生成式路线缺少可控动作接口和三维一致性，于是走向交互式、3D/4D 几何世界模型（第5、8章）。
7. 画面难以保持持久规则和可检查后果，于是把选定演化交给代码（第9章）。
8. 长序列与真实机器人分布偏移，需要状态空间模型、在线自适应和 WAM（第7、10章）。
9. 多个决策者共享同一个未来，需要多智能体世界模型（第11、12章）。
10. 跨具身、跨尺度、安全可审计，需要通用世界模型路线图与治理（第13章）。

---

## 仓库结构

正文按单元拆分，编译入口、文献、封面和模板分开存放。

```text
book_revise/
├── README.md                 本书说明
├── CONTRIBUTING.md           贡献指南
├── LICENSE                   书稿与模板的许可说明
├── compile.sh                本地编译脚本
├── main.tex                  全书入口，按单元引入各章
├── docs/                     正文
│   ├── 00-frontmatter/       写在前面、致谢、符号表
│   ├── 01-foundations/       第一单元：第1--3章
│   ├── 02-models/            第二单元：第4--9章
│   ├── 03-systems/           第三单元：第10--12章
│   └── 04-evaluation/        第四单元：第13章
├── bib/reference.bib         全书参考文献
├── assets/
│   ├── cover/                封面与徽标
│   └── figures/              外部配图（当前示意图以 TikZ 为主）
├── template/                 ElegantBook 文档类与模板许可
├── scripts/clean.sh          清理编译中间文件
├── output/                   编译得到的阅读用 PDF
└── archive/                  重组前的单文件书稿、草稿和模板示例
```

修改某一章时，编辑 `docs/` 中对应文件即可。当前正文以 `docs/` 为准，`archive/` 只保存重组前的材料。

---

## 本地编译

### 环境

需要：

- TeX Live（建议较新版本）
- XeLaTeX
- `latexmk`（可选，有则优先使用）
- `biber`（必须；每章参考文献在独立的 `refsection` 中）
- 中文字体 Fandol（`FandolKai-Regular` 等）

Ubuntu / Debian 可按发行版安装 `texlive-xetex`、`texlive-lang-chinese`、`texlive-latex-extra`、`biber` 和 `latexmk`。macOS 可安装 MacTeX。

### 一键编译

在仓库根目录运行：

```bash
bash compile.sh
```

脚本会：

1. 把 `template/` 加入 TeX 搜索路径，以便找到 `elegantbook.cls`
2. 用 XeLaTeX + biber 编译 `main.tex`
3. 生成 `output/世界模型导论.pdf`

每章文献表依赖 biber。只运行一遍 `xelatex`，或改用 `bibtex`，章末参考文献会是空的。

### 手工编译

若不用脚本，可在仓库根目录执行：

```bash
export TEXINPUTS="./template:${TEXINPUTS:-}"
export BIBINPUTS="./bib:${BIBINPUTS:-}"
xelatex -interaction=nonstopmode -jobname=world-models-intro main.tex
biber world-models-intro
xelatex -interaction=nonstopmode -jobname=world-models-intro main.tex
xelatex -interaction=nonstopmode -jobname=world-models-intro main.tex

mkdir -p output
cp -f world-model-intro.pdf output/世界模型导论.pdf
```

### 清理

```bash
bash scripts/clean.sh          # 清理中间文件，保留 PDF
bash scripts/clean.sh --all    # 同时删除 PDF
```

---

## 写作约定

- 主线定义见第1章：世界模型要能表示状态、预测动作后果，并服务规划或决策。
- 评价一项工作时，同时标明它属于决策型还是生成式分支，以及证据落到 L0--L7 的哪一级。
- 2025--2026 年的许多结果仍来自预印本、技术报告或相关基准。正文尽量分开写已经核对的事实、作者报告的数字，以及仍待独立复现的结论。
- 符号以全书符号表为准。跨章术语第一次出现时给出中文说明。
- 每章末有习题，分为基础、思辨和实现三类。

---

## 如何贡献

欢迎纠错、补充核对过的文献，或改进某一章的讲解。具体流程见 [CONTRIBUTING.md](CONTRIBUTING.md)。

- **纠错与建议**：公式、术语、交叉引用、文献年份或表述不清，请直接指出所在章、节和原文。
- **内容补充**：新增工作请同时说明它在六轴框架中的位置、动作接口，以及目前公开的是哪一级证据。
- **编译相关**：若本地无法生成 PDF，请附上 TeX Live 版本和 `world-models-intro.log` 中的报错。

提交前请在本地运行 `bash compile.sh`，确认目录、交叉引用和章末文献表正常。

---

## 作者与致谢

本书由孙源良、吕凤毛、方政儒等编写。结构与内容曾得到王晋东老师的意见与鼓励。完整致谢见书稿前言后的致谢页。

本书讨论到的论文、技术报告、开源项目和公开基准，均以公开材料为依据。部分示意图参考了相应论文的思路。

---

## 相关资源

- 论文、数据集、基准与代码列表：[sun254667/awesome-world-models](https://github.com/sun254667/awesome-world-models)
- 排版模板：[ElegantBook](https://github.com/ElegantLaTeX/ElegantBook)（文档类见 `template/`）

---

## 合作联系

**合作联系微信号**：`taiyang_5666`

<table align="center">
  <tr>
    <th align="center" scope="col" width="50%">微信交流群</th>
    <th align="center" scope="col" width="50%">AI随想录 公众号</th>
  </tr>
  <tr>
    <td align="center" valign="middle">
      <a href="assets/具身智能技术交流群.jpg">
        <img src="assets/具身智能技术交流群.jpg" width="280" alt="具身交流群微信入群二维码，点击查看原图" />
      </a>
    </td>
    <td align="center" valign="middle">
      <a href="assets/AI随想录.jpg">
        <img src="assets/AI随想录.jpg" width="280" alt="AI随想录 微信公众号二维码" />
      </a>
    </td>
  </tr>
  <tr>
    <td align="center"><p align="center">扫码交流具身智能前沿技术</p></td>
    <td align="center"><p align="center">扫码关注 AI随想录 公众号。</p></td>
  </tr>
</table>

若二维码过期，请添加上述合作微信号入群。

---

## LICENSE

<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/"><img alt="知识共享许可协议" style="border-width:0" src="https://img.shields.io/badge/license-CC%20BY--NC--SA%204.0-lightgrey" /></a><br />本作品采用<a rel="license" href="http://creativecommons.org/licenses/by-nc-sa/4.0/">知识共享署名-非商业性使用-相同方式共享 4.0 国际许可协议</a>进行许可。

世界模型领域更新很快。本书会按版本继续修订。因作者也只是这个领域的普通学习者，疏漏在所难免，欢迎指出，也欢迎愿意把这条路线讲清楚的同行一起补充。