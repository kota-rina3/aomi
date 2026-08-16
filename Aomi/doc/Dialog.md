# Dialog — 对话框

`Aomi/Dialog.py` 提供 Deepin 风格的隐私条款对话框。

> 从本模块导入：`from Aomi.Dialog import AomiPrivacyDialog`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiPrivacyDialog` | `QDialog` | 隐私条款对话框 |

---

## `AomiPrivacyDialog`

Deepin 风格隐私条款对话框，无边框圆角 + 阴影，支持拖动。

```python
dlg = AomiPrivacyDialog(parent, title="隐私条款", title_align="center")
dlg.setButtonSize(120, 40)
dlg.setPrivacyText("隐私条款正文部分")
if dlg.exec() == QDialog.DialogCode.Accepted:
    ...  # 用户同意，继续
# 用户不同意时，进程已直接退出
```

### 构造参数

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父窗口 |
| `title` | `"隐私条款"` | 标题 |
| `width` | `400` | 对话框宽度 |
| `corner_radius` | `12` | 圆角半径 |
| `title_align` | `"left"` | 标题对齐：`"left"` / `"center"` |
| `button_width` | `0` | 按钮宽度（0 表示默认） |
| `button_height` | `0` | 按钮高度（0 表示默认） |

**默认行为**：

- 「不同意」：关闭窗口并退出整个进程（`QApplication.quit()`）。
- 「同意」：持久化同意状态、接受并销毁对话框，之后启动不再显示。
- 两个按钮之间带一条分隔线，按钮行水平居中。

### 公开方法

| 方法 | 说明 |
| --- | --- |
| `setPrivacyText(text)` | 设置正文内容 |
| `add_button(text) -> AomiPushButton` | 添加自定义按钮（尺寸由 `setButtonSize` 控制） |
| `setButtonSize(w, h)` | 设置按钮尺寸；`w`/`h` 为 0 表示该方向不强制（宽度默认最小 80） |

### 类方法（同意状态持久化）

| 方法 | 说明 |
| --- | --- |
| `is_agreed() -> bool` | 是否已同意隐私条款（跨启动持久化，基于 `QSettings`） |
| `reset_agreement()` | 清除“已同意”记录，下次启动将再次显示 |

### 示例：完整启动流程

```python
if not AomiPrivacyDialog.is_agreed():
    dlg = AomiPrivacyDialog()
    dlg.setPrivacyText("欢迎使用…")
    if dlg.exec() == QDialog.DialogCode.Accepted:
        pass  # 已同意
    else:
        sys.exit(0)  # 不同意时进程已在内部退出
```
