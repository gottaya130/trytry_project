# 换设备迁移规划（2026-12-17）

项目暂停中，后续在新设备继续。新设备有 GPT Pro（100 档）；DSH、豆包、文件夹都需在新设备重新配置。

## 谁需要重新配置

| 对象 | 需要重配？ | 说明 |
| --- | --- | --- |
| willump (Muse) | 否 | 云端运行，记忆、GitHub 连接、协作看板都在账号侧，换设备登录同一账号即可；我对仓库的读写不受设备影响 |
| GitHub 仓库 | 否 | 唯一事实来源，`gottaya130/trytry_project`，所有文件和决策都在里面 |
| 本地文件夹 | 是 | 新设备重新 `git clone` 到新路径（建议仍叫 `AI WORK`），不要拷贝旧 `.git` 和 `.local/` 登录态 |
| DSH | 是 | 无记忆：重装 + 重新登录 DeepSeek 账号 + 指向新文件夹 + 发接入提示词让它读 AGENTS.md 重建上下文 |
| 豆包 | 部分 | 有记忆功能，账号记忆会跟随；但仍需发一遍项目提示词对齐最新分工（Antigravity 已退出、DSH 升级、项目暂停状态） |
| GPT Pro | 是（新接入） | 发接入提示词，登记分工；建议角色：深度推理/方案审查/长文与代码审查，与 willump 协调、DSH 执行互补 |
| 浏览器登录态 | 是 | 小红书 profile 不迁移、不拷贝；新设备在 `.local/xhs-profile/` 重新人工扫码登录，先补 `.gitignore` |

## 新设备恢复顺序

1. 装 Git，登录 GitHub，`git clone https://github.com/gottaya130/trytry_project.git` 到新文件夹。
2. 先补 `.gitignore`（`.local/`、登录态、密钥、临时文件），再装其他 agent，避免误提交。
3. 装 DSH，登录 DeepSeek 账号，工作目录指向新文件夹，发 DSH 接入提示词。
4. 豆包登录同一账号，发对齐提示词（告知新分工与暂停状态）。
5. GPT Pro 发接入提示词，登记角色，更新 `AGENTS.md` 与协作看板。
6. willump 核对：仓库最新提交、PR #3 状态、看板恢复清单逐项勾选。
7. 修正 PR #3 的 Antigravity 过时引用后合并；meta.json 增 review/publish 字段对齐。
8. 一切就绪后在看板点「恢复项目」，先做 M3 只填表不发布演练。

## 安全红线（迁移时最容易踩）

- 不拷贝旧设备的浏览器 profile、Cookie、storage_state；登录态一律新设备人工扫码。
- 不把 token/API key 写进仓库或提示词；各 agent 用各自账号登录。
- 旧设备文件夹保留只读备份，确认新设备跑通后再清理。
