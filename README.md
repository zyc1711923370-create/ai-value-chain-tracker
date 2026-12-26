# AI 产业链追踪

从晶圆到 Token，持续追踪 AI 产业链各环节的价值分配与变化。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/value-chain-map-dark.png">
  <img alt="AI 产业链全景：从下到上依次为能源与数据中心、半导体与硬件、云与算力服务、模型层、中间层、应用层，右侧为横向主题" src="assets/value-chain-map-light.png">
</picture>

## 核心问题

**AI 产业的钱最终流向哪里？利润池在哪一层，未来又会如何迁移？**

## 按层浏览

| 层级 | 本层关注的问题 | 细分环节 | 页面 |
|---|---|---|---|
| 应用层 | 谁在为 AI 付费 | C 端应用、B 端应用、垂直行业、物理 AI | [查看](framework/06-applications.md) |
| 中间层 | 如何把模型变成产品 | 数据服务、开发工具链、智能体平台 | [查看](framework/05-middleware.md) |
| 模型层 | 智能由谁生产、怎么定价 | 闭源大模型、开源大模型、模型调用服务 | [查看](framework/04-models.md) |
| 云与算力服务 | 算力如何出租与融资 | 科技巨头云、新兴云厂商、算力租赁 | [查看](framework/03-cloud-compute.md) |
| 半导体与硬件 | 算力由哪些部件构成 | 芯片设计、代工与封装、存储、网络与光模块、服务器 | [查看](framework/02-semiconductors-hardware.md) |
| 能源与数据中心 | 算力需要多少电和地 | 电力与电网、制冷与配电、数据中心建设与运营 | [查看](framework/01-energy-datacenter.md) |
| 横向主题 | 哪些因素同时影响每一层 | 资本与融资、政策与地缘、人才与供给 | [查看](framework/07-cross-cutting.md) |

各层之间的资金流向和分层原则，见 [产业链总览](framework/00-overview.md)。

## 最新数据

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/hyperscaler-capex-dark.png">
  <img alt="四大科技巨头季度现金资本开支堆叠柱状图：2024年四季度723亿美元，2026年三季度2019亿美元" src="charts/hyperscaler-capex-light.png">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/hyperscaler-fcf-dark.png">
  <img alt="四大科技巨头各自的季度自由现金流柱状图：2026年三季度 Amazon 负348亿美元，Alphabet负91亿美元，Meta负12亿美元，Microsoft 正186亿美元" src="charts/hyperscaler-fcf-light.png">
</picture>

以上两图的口径、解读与数据来源见 [云与算力服务](framework/03-cloud-compute.md#数据图表)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/ai-chip-revenue-dark.png">
  <img alt="四家AI芯片公司最新一季收入对比：NVIDIA 1076亿美元，Broadcom 223亿美元，AMD 85亿美元，Marvell 27亿美元" src="charts/ai-chip-revenue-light.png">
</picture>

口径、解读与数据来源见 [半导体与硬件](framework/02-semiconductors-hardware.md#数据图表)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/semi-operating-margin-dark.png">
  <img alt="半导体各环节公司营业利润率对比：Micron 83%，SK hynix 80%，Samsung DS 72%，NVIDIA 67%，TSMC 59%，Foxconn 3.8%，Quanta 2.9%" src="charts/semi-operating-margin-light.png">
</picture>

制造、设备、封装、存储、网络、组装的完整图表见 [半导体产业链追踪](framework/02a-semiconductor-chain.md)。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="charts/ai-lab-compute-dark.png">
  <img alt="Anthropic季度收入与算力支出柱状图：算力支出占收入比重从2025年一季度的251%降至2026年二季度的48%，三季度回升至58%" src="charts/ai-lab-compute-light.png">
</picture>

口径、解读与数据来源见 [模型层](framework/04-models.md#数据图表)。

## 追踪体系

| 内容 | 说明 |
|---|---|
| [指标清单](tracker/kpi-list.md) | 按层整理的跟踪指标，注明可获得性和参考研报 |
| [数据源手册](tracker/data-sources.md) | 每个指标去哪找、怎么算、什么时候更新 |
| [研报笔记](research-notes/) | 每份研报的产业链定位与追踪方法拆解 |
| [研报索引](research-notes/index.csv) | 已收录研报的一览表 |
| [判断与修正记录](views/theses.md) | 基于追踪数据形成的判断，以及历次修正 |

## 更新日志

- 2026-12-26：新增半导体产业链追踪，覆盖八个环节
- 2026-12-26：加入第一组追踪数据：四大科技巨头季度现金资本开支
- 2026-12-26：加入四大科技巨头自由现金流
- 2026-12-26：加入 NVIDIA、Broadcom、AMD、Marvell 芯片收入对比
- 2026-12-26：加入 AI 公司算力账单
- 2026-12-26：统一全仓库图表配色
- 2026-11-29：项目建立；确定六层结构与横向主题；完成第一份研报拆解（Morgan Stanley AI 资金轨迹）；发布产业链全景图

## 研究方法

- **资料来源**：公开数据集（如 Epoch AI）、上市公司财报与公告、券商研究报告（仅引用观点与数据并注明出处，不转载原文）
- **追踪思路**：先拆解专业机构如何追踪每一层，再用公开数据复现其中可获得的指标
- **更新频率**：每两周一次
- **免责声明**：本项目为个人学习研究，不构成任何投资建议

## 目录说明

| 文件夹 | 内容 |
|---|---|
| `framework` | 产业链总览、六层分析及横向主题 |
| `tracker` | 指标清单、数据源手册、指标数据与双周更新 |
| `research-notes` | 研报索引与拆解笔记 |
| `views` | 判断与修正记录 |
| `assets` | 全景图等图片素材 |
| `scripts` | 生成图表的代码，例如首页全景图 |
| `data` | 公开数据集 |
| `charts` | 数据图表 |

## 关于作者

待补充
