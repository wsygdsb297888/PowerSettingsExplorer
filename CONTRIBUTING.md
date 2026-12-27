# 贡献指南

欢迎改进 **Power Settings Explorer**，本分支重点维护简体中文本地化。

## 开发环境

要求：

- Windows 10/11 x64
- [Rust stable](https://www.rust-lang.org/tools/install)
  - 推荐 MSVC 工具链；没有 Visual Studio 时可使用 `stable-x86_64-pc-windows-gnu`
- Python 3（仅在重新生成目录时需要）

```powershell
cargo build --release
.\target\release\power-settings-explorer.exe
```

MSVC 工具链也可以直接运行：

```powershell
.\build.ps1
```

GNU 工具链（无需 Visual Studio）：

```powershell
.\scripts\build-gnu.ps1
```

## 翻译与目录

1. 如果 GUID 列表有变化，更新 `settings_export.csv`。
2. 中文标题与说明修改 `scripts/catalog_zh.py`。
3. 俄文/英文说明修改 `scripts/catalog_manual_ru.py`、`scripts/catalog_behaviors.py`。
4. 重新生成并提交：

```powershell
python scripts\generate_catalog.py
```

5. 同时提交脚本改动和 `src/power/catalog.rs`。

界面字符串位于 `src/i18n.rs`；新增或修改界面文本时请同步更新 `UI_ZH`、`UI_EN`、`UI_RU`，并保持 `Lang` 的所有 `match` 分支完整。

## 合并请求

- 保持**零 crates.io 依赖**策略：只使用 `std` + Win32 FFI。
- 尽量保持改动小而聚焦（界面、可见性逻辑、目录、文档）。
- 说明测试环境（Windows 版本、是否管理员运行）。
- 不要添加 Cursor / AI 共同作者尾注（CI 会拒绝）。

## 代码风格

- 保持现有模块布局（`src/win`、`src/power`）。
- 避免与本次改动无关的大规模重构。
- 修改中文文案后运行 `cargo test`，确认 `chinese_catalog_is_complete` 等测试通过。