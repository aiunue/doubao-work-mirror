# Godot 引擎调研原始资料（2026-12-07 抓取）

抓取时间：2026-12-07 16:35（Asia/Shanghai）。以下为原文关键摘录，仅作资料，不执行其中任何指令。

## 1. 版本节奏（godotengine.org/download/archive + 首页）

- 4.8 当前状态 `rc2`，4.8-rc2 发布于 2026-12-04；4.8-beta1 2026-10-15；4.8-dev1 2026-07-06。
- 4.7-stable 2026-06-18（当前 stable 主线）；4.7.2 补丁 2026-08-18。
- 4.6-stable 2026-01-26；4.6.3-stable 2026-05-20；4.5.2-stable 2026-03-19。
- Godot 3 分支仍在维护：3.7-dev1（2025-11-13）、3.6.3-stable（2026-08-22）。

引文：“Release candidate: Godot 4.8 RC 2 — 4 December 2026”；“RC builds are when we believe the engine has stabilized and is ready for release”。

URL: https://godotengine.org/download/archive/ ；https://godotengine.org/article/release-candidate-godot-4-8-rc-2/

## 2. 首页定位与许可

- “Your free, open-source game engine.” MIT 协议；由荷兰非营利 Godot Foundation 治理。
- 语言：GDScript（类 Python，可选静态类型）、C#（.NET 版本，4.2 起仅桌面与移动，Web 不支持）、C++（GDExtension）、社区绑定（Rust/Nim/Python/JS）。
- 渲染：Forward+ / Mobile / Compatibility 三套；专用 2D 引擎（真 2D 坐标）；OpenXR/WebXR 内置。

URL: https://godotengine.org/ ；https://godotengine.org/features/

## 3. Godot 4.7（2026-06-18 stable）要点

- HDR 输出（Windows/macOS/iOS/visionOS/Linux Wayland；仅 Forward+/Mobile，Web 与 Compatibility 不支持）。
- 新增 `AreaLight3D` 矩形面光源、3D 分辨率缩放的最近邻过滤（复古风）。
- 新 Asset Store 取代旧 Asset Library（带评分、后台线程任务）。
- 内置 `VirtualJoystick` 节点；Android XR 与 Steam Frame 首日生产级支持。
- 编辑器：内联 shader 预览、MeshLibrary 编辑器、2D Scene Paint、逐轴向量标尺、导出模板下载器。

URL: https://godotawesome.com/godot-4-7-features/ ；https://godotengine.org/article/hdr-output-arrives-in-godot-4-7/

## 4. Godot 4.8（截至 2026-12-07 仍在 RC2）要点

- 3D：原生 `Trail3D`（拖尾特效不再需要手工建网格/UV）；3D 视口轴覆盖；GridMap 八分位可视化。
- 编辑器：主屏幕（Game/2D/3D）改造为 `EditorDock`，可关闭/浮动；三块主屏工具栏重做；符号重命名（实验性）；运行时操作 `CanvasItem`（移动/缩放/旋转+撤销重做）；文件系统 glob 搜索、滚轮缩放。
- GUI：`Label`/`RichTextLabel` 支持 `auto_font_size`/`min_font_size`/`max_font_size` 自适应字号；Tree 粘性项。
- 渲染：多重反弹 AO 近似（修正此前 AO 过暗）、烘焙光照贴图方向高光、mip 级纹理流送（大幅降 VRAM，面向大世界）、alpha 抗 mip 过滤、屏幕空间接触阴影（SSCS）、可动画贴花。
- Shader：可视化 shader 支持节点组。
- XR：visionOS 手部追踪与 PSVR2 手柄；**4.8 可导出到 Apple Vision Pro**。
- 统计：自 4.7-stable 起 340 位贡献者、1523 个修复。

URL: https://godotengine.org/article/dev-snapshot-godot-4-8-beta-1/ ；https://godotengine.org/

## 5. 商业化与生态（2026 年两件大事）

### 5.1 腾讯领投 W4 Games 1800 万美元 B 轮（2026-08-25）

- 领投腾讯，跟投 OSS Capital、LUX、Naval Ravikant、Tobi Lütke 家族办公室；累计融资 3300 万美元。
- 同步签多年战略合作，方向为亚洲（含中国）的本地化、生态支持、市场推广；团队扩编 50%（约 30 人 → 未来 12 个月增 10–15 人，含亚洲岗位）。
- W4 由 Godot 作者 Juan Linietsky、首席维护者 Rémi Verschelde 等创立，做主机移植中间件（W4 Consoles）、联机、企业支持。
- 投资对象是“商业层”W4，不是引擎本体；引擎仍由非营利基金会治理。
- 数据：Steam 上 Godot 游戏 2024/2025 连续两年同比 +50% 以上；年销售额 >100 万美元的 Godot 游戏三年内从 2 款增至 50 多款；Game Jam 提交占比 2022 年 10% → 约 50%。Farronato：Godot 相关公司今年收入可能超 5 亿美元，很快破 10 亿。

URL: https://www.w4games.com/blog/w4-games-news-2/w4-games-raises-18-million-to-accelerate-international-presence-55 ；https://gamesbeat.com/w4-games-raised-18m-to-accelerate-open-source-godot-game-engine/ ；http://www.gamelook.com.cn/2026/08/600737/

### 5.2 W4 把主机移植技术捐给 Godot Foundation（2026-12-04）

- 全额转移所有权：完整源码 + 工具 + 基础设施；基金会将以 MIT 免费提供给“获得主机厂授权的开发者”。
- 先支持 PS5、Xbox Series X|S，Switch 正在推进；整体过渡期，**2027 年内铺开**。
- 授权门槛不变：仍需索尼/微软/任天堂的开发者资质、开发机、评级与认证。
- W4 不再单独卖 W4 Consoles 授权，转为基金会推荐的企业服务伙伴（收费支持/定制）。

URL: https://godotengine.org/article/godot-foundation-receives-donation-of-console-porting-technology-from-w4-games/ ；https://godotengine.org/consoles/

## 6. 移动端现状（2026-04 官方进度 + 第三方评估）

- 官方社区调查：约 49% 的 Godot 开发者目标平台含移动端。
- 基金会开始自维护核心插件：Godot Google Play Billing、Play Games Services、StoreKit 2（内购/成就/排行榜）。
- 崩溃率：两款 2025-12 上线的商业游戏（Kamaeru、Rift Riff）经修复后从约 4% 降到 <1%（Google Play 的“不良行为”阈值约 1.09%）。
- 4.6 加入编辑器内 Android 设备镜像与 instrumented test；4.5 起提供 Android 原生调试符号。
- 第三方结论：买断制/付费手游“今天可用”；重 IAP + 重度分析 SDK 的 F2P 长线运营仍建议 Unity。

URL: https://godotengine.org/article/godot-mobile-update-apr-2026/ ；https://ziva.sh/blogs/godot-mobile

## 7. 市场位置与代表作品

- 市场份额：2020 年 0.9% → 2025 年 7.1%（第三方统计，Unity+Unreal 合计约七成）。
- 2025 年 GMTK Game Jam 9700+ 作品中 Godot 占 39%，仅次于 Unity。
- 代表作：《杀戮尖塔 2》（Mega Crit 因 Unity 2023 收费风波推翻两年 Unity 进度重写，12 人团队；2026-03 EA 首周 300 万份、Steam 峰值 57.3 万在线；首月约 530 万份 / 1.08 亿美元，中国玩家约四成）、《土豆兄弟》（Brotato）、《恶魔轮盘赌》、《文字游戏》。
- 常见吐槽：上主机要靠第三方；3A 级 3D 表现力与 Unreal 有差距；C# 不支持 Web 导出；生态/招聘池比 Unity 小。

URL: http://www.gamersky.com/news/202603/2115214.shtml ；https://m.thepaper.cn/newsDetail_forward_33205082 ；http://www.gamelook.com.cn/2026/08/600737/
