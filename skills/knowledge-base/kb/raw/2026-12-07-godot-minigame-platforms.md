# Godot 小游戏（微信/抖音）平台口径原始资料（2026-12-07 抓取）

抓取时间 2026-12-07 17:2x（Asia/Shanghai）。原文关键摘录，仅作资料。

## 1. 微信小游戏 代码包与分包

- 代码包总大小 ≤ 30M；主包 ≤ 4M；单个普通分包不限；单个独立分包 ≤ 4M。
- 上传文件有后缀白名单（含 wasm、br、astc、ktx、pkm、ogg、mp3、ttf 等）。
- 启动优化口径：首包 ≤ 4M 是硬指标，资源压缩/合并/分包/引擎插件/并行下载是主要手段。

URL: https://developers.weixin.qq.com/minigame/dev/guide/base-ability/code-package.html ；https://developers.weixin.qq.com/minigame/dev/guide/base-ability/subPackage/useSubPackage.html ；https://developers.weixin.qq.com/minigame/dev/guide/performance/perf-action-start2.html

## 2. 抖音小游戏 包体

- 未分包：代码包总 ≤ 20MB。
- 分包后：整体 ≤ 20MB（开通虚拟支付后可到 30MB）；主包 ≤ 4MB；单个分包 ≤ 20MB（开支付后 30MB）。
- 开放数据域目录 ≤ 4MB。
- 文件后缀白名单含 wasm、br、astc、mesh、heic 等。

URL: https://developer.open-douyin.com/docs/resource/zh-CN/codelabs/mini-game/ ；https://partner.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/basic-function/subpackages/

## 3. 抖音「必接」首页侧边栏复访

- 2023-11-24 起开启「必接审核」，未接入在新游首发与版本更新环节有拒审风险。
- 技术链路：game.js 运行时机同步监听 `tt.onShow` → `tt.checkScene` 判断宿主是否支持 → `tt.navigateToScene` 自动跳转侧边栏 → 依最新 onShow 返回值判奖励。
- 平台口径效果：平均次留 +12%、7 留 +8%。

URL: https://developer.open-douyin.com/m/docs/resource/zh-CN/mini-game/develop/guide/open-ability/sidebar/Introduction-for-tech ；https://partner.open-douyin.com/docs/resource/zh-CN/mini-game/operation1/user-ops/-retention/sidebar

## 4. 抖音官方 Godot 接入

- 仅支持特定版本 Godot，不支持自定义；当前为 **Godot 4.5（推荐）**。
- 兼容性：WebGL2；无 TCP/UDP；无多线程；无 GDExtension；无 C#；无 WebRTC；支持 ASTC/ETC2；FileAccess 包内只读 + user:// 读写；HttpRequest、WebSocket、Remote Debugger 可用。
- 音频基于 ScriptProcessor，部分旧版本不支持 STREAM 模式。
- 插件启用后导出界面出现 `tt-minigame` / `tt-minigame-subpackage` 预设；`.pck` 会被重命名为 `.bin`/`.br`，不计入包体。

URL: https://developer.open-douyin.com/docs/resource/zh-CN/mini-game/develop/guide/game-engine/godot/ ；https://developer.open-douyin.com/m/docs/resource/zh-CN/mini-game/develop/guide/game-engine/godot/sdk-usage-guide

## 5. 社区适配插件 AnranS/godot_for_minigame

- MIT；v0.3.4；112★ / 26 fork / 72 commits。
- 认证引擎模板仅 4.6.1.stable、4.6.3.stable、4.7.2.stable，需与编辑器版本/commit/工具链严格匹配，否则预检中断。
- 内置单线程 WebGL2 引擎（关 SIMD/WASM 异常/线程），JS 适配层 + `MiniGameSDK`（官网 API 页 316 个接口，广告 11 个：激励视频/Banner/插屏统一桥接）。
- 已知限制：单线程（无 Thread/GDExtension/C#/WebRTC）；**宿主无系统字体，中文必须内嵌并子集化 CJK 字体**；每次导出仅一个资源包，不支持自定义多分包；TikTok 分支存储/音频受限。

URL: https://github.com/AnranS/godot_for_minigame ；https://anrans.github.io/godot_for_minigame/api/

## 6. 变现与资质

- 微信流量主开通（三选一）：累计 UV > 500 且无违规；或开通游戏圈+有效活跃并发布 5 篇官方帖；或同主体已有小程序已开通流量主并持续一季变现。
- 微信 IAA 激励（2026-08-20 起）：注册用户 30 天广告流水 40% 或 180 天 35%，要求累计活跃 >3 分钟。
- 微信 IAP 资质：版号核发单 + 软著（均必填）。
- 抖音资质：软著必填，同一软著仅支持一款在线小游戏，游戏名须与软著登记名一致；版号视变现方式要求。
- 软著时限：法定自受理日起 60 日内审查；常规约 30 个工作日；加急 3–30 个工作日，加急费约 1000–5000 元；官方登记费已取消。

URL: https://developers.weixin.qq.com/minigame/dev/guide/open-ability/ad/ad ；https://developers.weixin.qq.com/minigame/introduction/commercialization/guide/ad-monetization.html ；https://developers.weixin.qq.com/minigame/introduction/guide/zzsh-iap.html ；https://microapp.bytedance.com/docs/zh-CN/mini-game/operation/operation-norms-for-mini-game/credential-norms-for-mini-game/ ；https://www.ccopyright.com/index.php?optionid=1079

## 7. CI 与模板项目

- abarichello/godot-ci：无头导出 Docker，镜像必须按 Godot 版本钉死（不能 latest）；无头导出失败可套 `xvfb-run`；GUT 可 `--headless` 跑。
- InvadingOctopus/comedot（MIT，适配 4.7）、brettchalupa/godot_skeleton（MIT）、ForlornU/TopdownStarter（MIT，4.3）。

URL: https://skillmd.com/skills/alterlab-ieu/game-ci-pipeline ；https://godotengine.org/asset-library/asset/edit/20654 ；https://softono.com/software/godotskeleton ；https://godotengine.org/asset-library/asset/edit/9958
