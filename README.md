# Power Settings Explorer（简体中文版）

Windows 10 / 11 电源设置可见性管理工具：显示或隐藏  
**控制面板 → 电源选项 → 更改计划设置 → 更改高级电源设置** 中的条目。

使用 Rust 编写，**不依赖任何 crates.io 第三方库**（仅 `std` 与 Win32 FFI）。  
只修改设置项的**可见性**，不会修改交流/直流超时或其他数值。

> **非官方简体中文版声明**
>
> 本仓库是基于 [WtekSupport/PowerSettingsExplorer](https://github.com/WtekSupport/PowerSettingsExplorer) 的第三方简体中文汉化分支（`feat/zh-cn`），**与原作者无关**，也不代表原作者立场。
> 原项目版权归原作者及贡献者所有，本分支沿用原始 **MIT** 许可证并保留版权声明（见 [LICENSE](LICENSE)）。
> 本分支仅补齐简体中文界面、中文目录说明，并修复中文 Windows 下的界面与输入问题；原版功能问题请前往原项目仓库反馈。

---

## 功能

- 从 Windows 注册表实时读取电源子组和设置项的树形列表
- **简体中文 / English / Русский** 三语界面，可随时切换并保留选中、展开状态
- 分段说明（用途 / 行为 / 实用建议 / 分组信息等），154 条内置目录条目均已提供中文说明
- 可见性三态：**显示 · 隐藏 · 自动**
  - **显示** — 在高级电源设置中显示
  - **隐藏** — 隐藏（`POWER_ATTRIBUTE_HIDE`）
  - **自动** — 删除 `Attributes`（Windows 默认行为）
- **可见性预设** — 一键对整棵树应用方案（内置预设 + 保存/加载 `.preset` 文件）
- 启动时申请管理员权限（UAC）

## 直接运行

已编译的简体中文版位于：

```text
dist\power-settings-explorer-zh-CN.exe
```

首次启动会弹出 UAC 提示，确认后即可使用。应用只在切换“显示 / 隐藏 / 自动”或应用预设时写入注册表。

## 使用说明

1. 启动 `.exe` 并同意 UAC 提示。
2. 在左侧树中选择分组或具体设置项。
3. 右侧查看中文说明。
4. 对具体设置项点击 **显示 / 隐藏 / 自动**，立即写入注册表。
5. 或选择顶部 **预设** 后点击 **应用**，确认后会批量更新整棵树的可见性；批量应用前会自动在 `%LOCALAPPDATA%\PowerSettingsExplorer\backups\` 生成备份快照。
6. **另存为…** 将当前可见性保存为 `.preset` 文件；**加载…** 可从磁盘载入预设。
7. 关闭并重新打开 Windows 的 **高级电源设置** 窗口查看结果。

### 内置预设

| 预设 | 效果（整棵树） |
|------|----------------|
| Windows 默认（全部自动） | 所有设置项设为 **自动** |
| 已收录项目（显示） | 目录中收录的条目设为 **显示**，其余设为 **隐藏** |
| 基础项目 | 睡眠、显示、电池、电源按钮分组设为 **显示**；未命名 OEM 条目设为 **隐藏**；其余 **隐藏** |
| 进阶调优 | 处理器、硬盘、PCIe、USB、睡眠、显卡等分组设为 **显示**；未命名 OEM 条目设为 **隐藏**；其余 **隐藏** |

## 系统要求

| | |
|---|---|
| 系统 | Windows 10 / 11 x64 |
| 权限 | 管理员（启动时自动请求 UAC） |
| 构建（推荐） | Rust stable，MSVC 工具链 |
| 无 Visual Studio 时 | Rust stable GNU 工具链（见下方脚本） |

## 从源码构建

### 方式一：MSVC 工具链（上游默认）

```powershell
cargo build --release
```

输出：`target\release\power-settings-explorer.exe`。

或运行 `.\build.ps1`。

UAC 清单通过 `.cargo/config.toml` 中的 `/MANIFESTUAC:level='requireAdministrator'` 嵌入。

### 方式二：GNU 工具链（无需安装 Visual Studio）

```powershell
rustup toolchain install stable-x86_64-pc-windows-gnu --profile minimal
.\scripts\build-gnu.ps1
```

脚本会：

- 自动生成 GNU 工具链缺少的 `powrprof`、`shlwapi`、`uxtheme` 导入库；
- 使用英文临时目录作为 `CARGO_TARGET_DIR`（MinGW `ld` 不支持中文输出路径）；
- 编译 Release 并复制到 `dist\power-settings-explorer-zh-CN.exe`。

> 说明：GNU 构建不嵌入 MSVC 的 UAC/Common Controls 清单，程序仍会在启动时通过 `ShellExecuteW("runas")` 自动请求管理员权限；如需完整清单与最佳视觉样式，优先使用 MSVC 工具链。

## 修改目录说明

目录由脚本生成，源数据在 `settings_export.csv`：

- `scripts/catalog_zh.py`：简体中文标题、分组名与分段说明。
- `scripts/catalog_manual_ru.py` / `scripts/catalog_behaviors.py`：俄文/英文说明来源。
- 修改后重新生成：

```powershell
python scripts\generate_catalog.py
```

生成结果：`src/power/catalog.rs`（三语条目）。

## 安全提示

- 批量修改前建议创建系统还原点或导出注册表。
- 程序主要设置或删除现有 `PowerSettings` 键下的 `Attributes` DWORD。
- 不会改动交流/直流数值。
- 详见 [SECURITY.md](SECURITY.md)。

## 项目结构

```text
src/
  main.rs                入口与崩溃日志
  i18n.rs                zh-CN / EN / RU 三语界面字符串
  power/                 扫描、可见性、预设、三语目录
  win/                   Win32 FFI、UI、注册表、powrprof
scripts/
  generate_catalog.py    目录生成器
  catalog_zh.py          中文目录数据
  build-gnu.ps1          GNU 工具链构建脚本
.github/workflows/       CI 与发布
```

## 贡献

请保持 **不引入 crates.io 依赖** 的策略。详见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可证

[MIT](LICENSE)