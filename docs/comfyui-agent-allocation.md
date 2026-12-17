# ComfyUI 生图/视频项目：分工与 Skill 选型（2026-12-17）

生产通道全用本地 ComfyUI，不用云端生图额度。

## 分工

| 角色 | 职责 | 为什么 |
| --- | --- | --- |
| willump (Muse) | 协调、任务拆解、生产台与仓库管理、审查 | 云端常驻，有记忆和 GitHub 连接 |
| GPT Pro | 导演：创意、提示词工程、工作流设计、成片视觉审查 | 推理与视觉理解强，适合判断好不好、怎么改 |
| DSH | 操作员：通过 MCP 调用本地 ComfyUI，批量执行、参数扫描、结果回传 | 本地运行、便宜、插件化；但视觉判断弱，不做质量裁决 |
| 豆包 | 中文脚本、文案、标题、配音稿 | 中文内容最顺手 |
| ComfyUI | 唯一生产通道：生图、生视频 | 本地 GPU，无额度限制，工作流可复现 |
| 人 | 最终审核、发布决定 | 账号与质量底线 |

关键原则：**GPT 出脑子，DSH 出手，ComfyUI 出活。** DSH 不判断图片好坏，只执行和回传；质量判断由 GPT Pro / willump / 人完成。

## Skill / MCP 选型（给 DSH）

1. **artokun/comfyui-mcp**（首选调教包）：MCP server + 42 个 AI skills（Flux、WAN、LTX 视频、Qwen、Z-Image 等模型指南、工作流配方、排障），本地优先，支持任意 LLM。https://github.com/artokun/comfyui-mcp
2. **Comfy-Org 官方 comfy-local / comfy-mcp**：官方 stdio MCP，驱动本地 ComfyUI（经 comfy-cli）；官方 comfy-skills 仓库含 generate-image / generate-video 等 skills。https://github.com/Comfy-Org/comfy-skills
3. **Zhishulo/dsh-comfyui-art**：专为 DSH 的插件包，文生图/图生图 MCP，开箱工作流；适合快速验证 DSH→ComfyUI 链路。https://github.com/Zhishulo/dsh-comfyui-art

## 安装纪律

- 第三方代码先审查再安装，固定版本，不盲装；DSH 是预览版软件，只在仓库目录内操作。
- ComfyUI 只监听 127.0.0.1，不开公网端口；MCP 工具超时设足（生图/视频分钟级）。
- 模型与工作流文件进仓库登记（名称、来源、版本、参数），大模型权重不进 git。
- 先跑通一条最小链路（文生图一张）再扩到视频工作流。
