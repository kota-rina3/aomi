# Card — 卡片容器

`Aomi/Card.py` 提供圆角卡片容器。

> 从本模块导入：`from Aomi.Card import AomiCard`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiCard` | `QWidget` | 圆角卡片容器 |

---

## `AomiCard`

圆角卡片容器，支持自定义圆角半径与可选阴影。

```python
card = AomiCard()
card.setCardRadius(16)
card.enable_shadow()
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

### 公开方法

| 方法 | 说明 |
| --- | --- |
| `setCardRadius(radius)` | 设置圆角半径（px），立即重新应用样式 |
| `cornerRadius() -> int` | 返回当前圆角半径（默认 `12`） |
| `enable_shadow()` | 启用卡片阴影 |

> 实现细节：通过 `WA_StyledBackground` + `cssClass="card"` 属性选择器让 QSS 背景生效；阴影使用 `make_shadow` 生成。

往卡片中添加子控件与普通 `QWidget` 一致（设置 `QHBoxLayout` / `QVBoxLayout` 等布局即可）。
