# ComboBox — 下拉选择框

`Aomi/ComboBox.py` 提供圆角下拉选择框与字体选择框，下拉列表采用自绘圆角卡片 + 柔和阴影。

> 从本模块导入：`from Aomi.ComboBox import AomiComboBox, AomiFontCombo`

## 控件列表

| 控件 | 基类 | 说明 |
| --- | --- | --- |
| `AomiComboBox` | `QComboBox` | 下拉选择框 |
| `AomiFontCombo` | `QFontComboBox` | 字体选择框 |

---

## `AomiComboBox`

Deepin 风格下拉选择框 — 圆角 + 自绘箭头 + 圆角下拉列表 + 亮暗主题自适应。

```python
combo = AomiComboBox()
combo.addItems(["选项一", "选项二", "选项三"])
combo.currentIndexChanged.connect(lambda i: print(i))

# 可编辑模式
combo.setEditable(True)
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**特性**：

- 下拉列表使用自绘圆角卡片 + 阴影（QPainter 抗锯齿，非 QSS / mask 的硬边）。
- 列表项 hover 高亮（强调色 + 白字），选中项保持浅蓝背景。
- 自动跟随 `AomiTheme` 切换亮 / 暗样式。
- 支持可编辑模式（`setEditable(True)`）。
- 下拉箭头为运行时生成的抗锯齿 V 形 PNG。

---

## `AomiFontCombo`

Deepin 风格字体选择框 — 复用 `AomiComboBox` 的圆角自绘下拉列表与主题自适应。

```python
combo = AomiFontCombo()
combo.setDefaultFont("Microsoft YaHei")
combo.currentFontChanged.connect(lambda f: print(f.family()))
```

| 参数 | 默认 | 说明 |
| --- | --- | --- |
| `parent` | `None` | 父控件 |

**特性**：

- 自动列出系统可用字体，下拉每项用对应字体渲染（预览）。
- 关闭状态显示区用当前选中字体渲染，字号固定 16px。
- 输入框设为只读，避免手动输入。

### 方法

| 方法 | 说明 |
| --- | --- |
| `setDefaultFont(family)` | 设置默认（当前选中）字体 |
| `preload()`（静态） | 立即在后台线程预热字体数据库（需 `QApplication` 已完全构造） |

> 说明：模块导入后会自动等待 `QApplication` 就绪并在后台预热字体数据库，通常无需手动调用 `preload()`。
