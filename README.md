# doubao-work

豆包办公模式的「技能 + 知识库」单一真源仓库。

## 结构（目标态）

```
kb/                       # 知识库（LLM Wiki 模式）：AGENTS.md 规则 / index.md 索引 / raw / wiki
skills/knowledge-base/    # 知识库读写入口技能
skills/wechat-miniprogram-dev/  # 微信小程序开发技能
```

`cloudbase` 技能不纳入本仓库——它是上游 MIT 项目 TencentCloudBase/cloudbase-skills 的原样副本，需要时重新安装或 clone 上游即可。

## 为什么是 git

平台自带的「技能目录」只是起点快照，不是实时同步：某台机器上的技能会随着各自修改而漂移。会话（context）同样不可迁移。所以跨机器复用只能靠一个共同的远端：进来先 `pull`，结论当轮 `commit && push`。

## 同步协议

1. 进任务前：`git pull --rebase`
2. 产出可复用结论时，按 `kb/AGENTS.md` 的 ingest 规则写页，更新 `kb/index.md` 与 `kb/log.md`
3. 收尾：`git add -A && git commit -m "..." && git push`
4. 换机器/换 Agent 时：clone 仓库 → 把 `skills/*` 复制或链接到本机 `.user_skills/` → 把 `kb/` 放到 `skills/knowledge-base/kb/`

## 状态

仓库已建（私有），**尚未接入推送凭据**：云端沙箱没有 GitHub token，因此当前内容以版本化资产包形式发布（每版一个 tar.gz 链接，记录在 `kb/log.md`）。拿到 token（`repo` 权限）后即可改为直接 push/pull。
