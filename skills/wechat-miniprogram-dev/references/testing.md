# 测试：能在无开发者工具的环境里做到哪一层

公众号：`/miniprogram/dev/devtools/auto/`（自动化）、`/miniprogram/dev/devtools/minitest/`（单测）。

## 三层能力，按依赖划分

| 层 | 用什么 | 需要开发者工具 | 能验证什么 |
|---|---|---|---|
| 静态校验 | 自写 Node 脚本 | 否 | JSON 合法、`pages` 与磁盘四件套一致、分包路径存在、`requiredPrivateInfos` 与代码里调的隐私接口对齐、主包体积估算 |
| 组件/逻辑单测 | `jest` + `miniprogram-simulate` | 否 | 自定义组件渲染、属性、`setData`、事件回传、`querySelector` 后的 DOM 文本 |
| 页面 E2E / 真机 | `miniprogram-automator` + 开发者工具 CLI | 是 | 页面跳转、真实渲染、`wx.*` 接口、真机差异 |

结论：**整站逻辑与组件行为可在本机跑，页面级与真机必须靠开发者工具。** 不要用单测通过去承诺"功能验收通过"。

## 组件单测：实测可用的配方

在项目外或项目内建 `__tests__`，装：

```bash
npm i -D jest@29 jest-environment-jsdom@29 miniprogram-simulate@1
```

测试文件必须带 jsdom 环境注释，否则 `miniprogram-simulate` 报 `window is not defined`：

```js
/**
 * @jest-environment jsdom
 */
const simulate = require('miniprogram-simulate')
const path = require('path')

test('渲染 + 点击 + 事件', async () => {
  const id = simulate.load(path.join(__dirname, '../components/counter'))
  const comp = simulate.render(id)
  comp.attach(document.createElement('parent-wrapper'))
  expect(comp.dom.textContent.trim()).toBe('n: 0')

  comp.querySelector('.box').dispatchEvent('tap', { bubbles: true, composed: true })
  await simulate.sleep(10)          // 关键：等 setData 落盘再断言
  expect(comp.instance.data.count).toBe(1)
  expect(comp.dom.textContent.trim()).toBe('n: 1')
})
```

两个必踩的坑：

- `dispatchEvent` 不带 `{ bubbles: true }`，事件到不了绑定节点，断言看起来"功能坏了"。
- 不 `await simulate.sleep(10)` 就断言，`setData` 还没重渲染，永远是初始值。

`simulate.load` 的入参是**组件目录绝对路径**（目录里放 `xxx.js/.json/.wxml/.wxss`，`.json` 里必须 `"component": true`）。

## 页面 E2E 的正确姿势

`miniprogram-automator` 通过开发者工具 CLI 暴露的端口驱动，前置是：

1. 开发者工具已安装且用小程序管理员/开发者微信登录；
2. 设置里打开「安全设置 → 服务端口」；
3. 项目已用正式 AppID 打开过一次。

```js
const automator = require('miniprogram-automator')
const miniProgram = await automator.launch({ projectPath: '/abs/proj', cliPath: '/path/to/cli' })
const page = await miniProgram.reLaunch('/pages/index/index')
await page.waitFor(500)
console.log(await page.$('.title'))
await miniProgram.close()
```

Linux 服务器上没有开发者工具，这条路只能在 Windows/macOS 本地跑；跨机器时把工程同步过去再跑。

## 上传前的必过项

1. 静态校验脚本全绿；
2. 组件单测全绿；
3. `miniprogram-ci` 的 `upload` 返回 `__APP__` 体积（主包 ≤ 2MB）；
4. 真机走一遍登录、支付、上传、分享这些只有真机才准的路径；
5. 断网、接口 500、空列表三种异常态各看一眼。

## 不该我承诺的

- 「审一定能过」：审核是人工判断，只能按 `review-rejections.md` 把已知驳回点清掉。
- 「线上没问题」：体验版通过 ≠ 线上，灰度期还要看真实用户日志。
