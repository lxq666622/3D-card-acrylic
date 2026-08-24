# 3D Card Acrylic Skill

Agent / Codex / ChatGPT 获取这个仓库后，应先读取根目录 `SKILL.md`，再以 `index.html` 作为唯一默认母版继续修改。

## 能做什么

- 改亚克力材质、透明度、磨砂、边缘高光
- 改卡片颜色、亮度、饱和度、环境发光
- 调整 3D 环形布局、卡片尺寸、透视、纵深和间距
- 调整自动巡航、拖拽、吸附和滚轮缩放
- 调整卡片呼吸、整组起伏、单卡轻呼吸 / 微震动
- 修改卡片字段、字体和字号
- 保证卡片文字层始终不参与材质 blur
- 调整左侧浮动信息卡
- 将卡片模块嵌入其他 HTML

## 仓库结构

```text
3D-card-acrylic/
├─ SKILL.md
├─ README.md
├─ index.html
├─ references/
│  ├─ parameter-map.md
│  └─ modification-rules.md
├─ examples/
│  └─ user-prompts.md
└─ scripts/
   ├─ validate_asset.py
   ├─ smoke_test.py
   ├─ render_preview.py
   └─ run_all_checks.py
```

## 最重要的硬规则

**卡片材质可以模糊，文字层不参与景深 blur / backdrop-filter。**

## 验收

每次修改母版后依次执行：

```bash
python scripts/validate_asset.py index.html
python scripts/smoke_test.py index.html
python scripts/render_preview.py index.html preview.png
```

也可以一条命令执行：

```bash
python scripts/run_all_checks.py
```

三项全部通过后再交付。
