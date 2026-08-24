---
name: 3d-card-acrylic
version: 1.0.1
description: 用于改造、定制和扩展 3D 亚克力卡片环绕组件。基于单文件 HTML 模板，支持材质、颜色、环形布局、动效、呼吸系统、文字、浮动信息卡及交互参数调整。
---

# 3D Card Acrylic Skill

## 适用场景

当用户提出以下需求时使用本 Skill：

- “帮我改这套 3D 卡片”
- “把卡片改成蓝色 / 金色 / 更透明 / 更暗”
- “卡片太亮 / 太糊 / 太大 / 太靠前”
- “调整 3D 环绕、纵深、间距、透视、自动巡航”
- “卡片要呼吸 / 微震动 / 更有生命感”
- “卡片文字要更大 / 更清楚 / 改字段”
- “左上浮动信息卡位置、大小、内容要调整”
- “保留卡片组件，嵌入另一个网页”

默认基线文件：`index.html`。

---

## 核心原则

### 1. 文字永远保持矢量清晰

这是硬规则：

- 文字层必须与材质层分离。
- 文字不参与 `blur`。
- 文字不参与 `backdrop-filter`。
- 文字不因为卡片景深而变糊。
- 可通过透明度表现远近，但不要牺牲清晰度。
- 默认字体优先：`PingFang SC` / 苹方。

关键结构应继续保留：

```html
<div class="folder-card-art">...</div>
<div class="folder-text-layer">...</div>
```

文字层应保持：

```css
filter:none!important;
backdrop-filter:none!important;
text-rendering:geometricPrecision;
```

### 2. 材质与文字分层

- `folder-card-art`：允许透明、模糊、亮度、饱和度、发光、景深。
- `folder-text-layer`：只负责文字，不参与材质滤镜。

### 3. 用户调参优先，不把参数写死

如果用户说“可调”“不要限制”，优先把参数做成设置项。

特别是：

- 卡片整体倍率
- 卡片宽高
- 文字字号
- 浮动卡大小 / 位置
- 呼吸强度 / 周期
- 卡片亮度 / 饱和度 / 环境发光

对于字号等用户明确要求“不设上限”的参数，不添加 `max`。

### 4. 不破坏现有交互

修改后默认保留：

- 鼠标拖动旋转
- 松手吸附
- 点击卡片居中
- 自动巡航
- 滚轮缩放
- 设置持久化
- 卡片文字编辑
- 浮动信息卡拖动 / 缩放

---

## 基线功能地图

### A. 3D 几何与环形布局

主要参数：

- `perspective`
- `scale`
- `cardWidth`
- `cardHeight`
- `activeScale`
- `orbitScale`
- `orbitRearScale`
- `orbitRadiusX`
- `orbitRadiusZ`
- `orbitHeight`
- `orbitLean`
- `orbitOffsetX`
- `orbitOffsetY`

### B. 亚克力材质

主要参数：

- `blur`
- `glow`
- `acrylic`
- `frost`
- `rim`
- `reflection`
- `lookBrightness`
- `lookSaturation`
- `lookGlow`

### C. 卡片颜色

支持：

- 页面背景色
- 主色
- 高光色
- 暗部色
- 闲置边缘色
- 多套颜色预设

颜色预设集中在 `CARD_PRESETS`。

### D. 卡片呼吸系统

系统级：

- 总开关 `breathEnabled`
- 舞台环境光呼吸 `breathStage`
- 环境氛围团呼吸 `breathAmbient`
- 整组卡片轻微起伏 `breathDeck`
- 呼吸周期 `breathSpeed`
- 呼吸强度 `breathAmount`

当前选中卡片三档：

- `off`：关闭
- `gentle`：轻呼吸
- `jitter`：微震动

用户说“卡片轻微震动”时，优先使用 `jitter`，并控制强度，避免像抖屏。

### E. 卡片文字

可编辑字段：

- 名称
- 编号
- 数量
- 状态

字号：

- `cardCodeFontSize`
- `cardNameFontSize`
- `cardMetaFontSize`

### F. 左侧浮动信息卡

可调：

- X / Y
- 宽 / 高
- 旋转角度
- 透明度
- 显隐
- 标题 / 数量 / 百分比 / 说明
- 各字号

浮动卡支持直接拖动和右下角拖拽缩放。

---

## 执行流程

### Step 1：理解用户要改哪一层

先把需求归类为：

1. 材质
2. 颜色
3. 几何 / 环形布局
4. 动效 / 呼吸
5. 文字
6. 浮动信息卡
7. 交互
8. 嵌入 / 模块化

如果用户只是明确要求直接改，不重复问确认。

### Step 2：优先修改基线，不重写

始终从 `index.html` 或用户提供的最新版本继续修改。

禁止：

- 无故重写整个页面
- 回退旧版本
- 删除用户已经确认的功能
- 把卡片文字重新塞回模糊材质层

### Step 3：参数化

如果需求可能继续迭代，优先做成设置项，而不是只改一个固定 CSS 值。

### Step 4：检查隔离性

确认新增代码只影响卡片模块，避免污染页面其他元素。

优先作用域：

```css
.folder-stage ...
.folder-card ...
.stack-progress ...
.panel ...
```

不要使用过宽的全局选择器改造业务页面。

### Step 5：验收

修改后至少检查：

- HTML 可打开
- JS 无语法错误
- 12 张卡片正常生成
- 拖动旋转正常
- 点击居中正常
- 滚轮缩放正常
- 自动巡航正常
- 颜色面板正常
- 呼吸系统正常
- 文字保持清晰
- 设置保存正常

必须依次运行：

```bash
python scripts/validate_asset.py index.html
python scripts/smoke_test.py index.html
python scripts/render_preview.py index.html preview.png
```

或执行：

```bash
python scripts/run_all_checks.py
```

验收门槛：三项均返回成功；浏览器不得出现 console error / page error；再交付。

---

## 常见需求对应修改位置

### “卡片太亮”
优先调整：

- `lookBrightness`
- `lookGlow`
- `glow`
- 激活卡片 `box-shadow`

不要靠降低文字亮度解决。

### “卡片太糊”
优先调整：

- `blur`
- `backdrop-filter`
- `folder-core` / `folder-paper` 的 blur

文字层禁止修改为 blur。

### “文字看不清”
检查：

1. `folder-text-layer` 是否仍独立
2. 是否有父级 `filter` 作用到文字
3. 文字对比度和 `text-shadow`
4. 是否被整体 opacity 降得过低

### “卡片更有生命感”
优先：

- `gentle` 轻呼吸
- `jitter` 微震动
- 整组 `breathDeck`
- 环境 `breathAmbient`

避免过大位移和高频抖动。

### “增加更多颜色方案”
在 `CARD_PRESETS` 增加预设，同时让预设卡片 UI 自动渲染。

每套至少包含：

```js
{
  label,
  pageBg,
  preset,
  main,
  highlight,
  shadow,
  idle,
  lookBrightness,
  lookSaturation,
  lookGlow
}
```

---

## 输出要求

完成修改后，交付：

1. 修改后的 HTML
2. 简短变更说明
3. 复核截图
4. 校验与 smoke test 通过结果

不要只给代码片段，除非用户明确只要片段。
