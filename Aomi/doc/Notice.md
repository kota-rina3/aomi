# Notice — 通知提示

`Aomi/Notice.py` 提供轻量级浮层通知提示（Toast）。

> 从本模块导入：`from Aomi.Notice import AomiToast`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiToast` | `QWidget` | 浮层通知提示 |

---

## `AomiToast`

浮层通知提示，自动消失，固定在 parent 窗口内部（顶部居中）。

```python
AomiToast.show_message(parent, "操作成功！", duration=2000)
```

### 静态方法

| 方法 | 说明 |
| --- | --- |
| `show_message(parent, text, variant="info", duration=2000)` | 在 `parent` 顶部居中显示一条 toast，自动淡入并在 `duration` 毫秒后关闭 |

#### 参数

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | — | 宿主窗口（toast 作为其子控件固定并跟随移动） |
| `text` | — | 提示文字 |
| `variant` | `"info"` | 提示类型：`"info"` / `"success"` / `"warning"` / `"danger"` |
| `duration` | `2000` | 显示时长（毫秒） |

**variant 对应背景色**：

| variant | 背景色 |
| --- | --- |
| `info` | `#1A1A1A` |
| `success` | `#34C759` |
| `warning` | `#FF6D00` |
| `danger` | `#FF3B30` |

```python
AomiToast.show_message(self, "保存成功", variant="success", duration=1500)
AomiToast.show_message(self, "操作失败", variant="danger")
```
