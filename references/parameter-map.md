# Parameter Map

## 几何与环形

| 参数 | 作用 |
|---|---|
| perspective | 3D 透视强度 |
| scale | 整体缩放 |
| cardWidth / cardHeight | 卡片尺寸 |
| activeScale | 当前卡片倍率 |
| orbitScale | 环形整体尺寸 |
| orbitRearScale | 后排最小倍率 |
| orbitRadiusX | 横向半径 |
| orbitRadiusZ | 纵深半径 |
| orbitHeight | 环面起伏 |
| orbitLean | 卡片侧倾 |
| orbitOffsetX / Y | 整体位置 |

## 材质

| 参数 | 作用 |
|---|---|
| blur | 景深模糊 |
| glow | 卡片环境光 |
| acrylic | 亚克力透明度 |
| frost | 内部磨砂强度 |
| rim | 边缘高光 |
| lookBrightness | 整体亮度 |
| lookSaturation | 饱和度 |
| lookGlow | 环境发光感 |

## 动效

| 参数 | 作用 |
|---|---|
| selectDuration | 点击跳转时长 |
| snapDuration | 松手吸附时长 |
| highlightDuration | 高光切换时长 |
| orbitInertia | 惯性 |
| cruiseSpeed | 自动巡航速度 |
| breathSpeed | 呼吸周期 |
| breathAmount | 呼吸强度；配置内部使用 0~1.x，设置面板以百分比输入，必须经 `v/100` 转换 |

## 呼吸模式

- off：关闭
- gentle：轻呼吸
- jitter：微震动

## 文字

- cardCodeFontSize
- cardNameFontSize
- cardMetaFontSize

## 浮动信息卡

- progressX / progressY
- progressWidth / progressHeight
- progressRotate
- progressOpacity
- progressVisible
- progressTitleFontSize
- progressCountFontSize
- progressValueFontSize
- progressUnitFontSize
- progressLabelFontSize
