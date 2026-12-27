#![cfg_attr(not(test), windows_subsystem = "windows")]

mod backup;
mod guid;
mod i18n;
mod power;
mod win;

fn install_panic_hook() {
    std::panic::set_hook(Box::new(|info| {
        let lang = i18n::initial_lang();
        let mut msg = match lang {
            i18n::Lang::Zh => format!("电源设置资源管理器崩溃：\n\n{info}\n"),
            i18n::Lang::Ru => format!("Power Settings Explorer crashed:\n\n{info}\n"),
            i18n::Lang::En => format!("Power Settings Explorer crashed:\n\n{info}\n"),
        };
        if let Some(base) = std::env::var_os("LOCALAPPDATA") {
            let dir = std::path::PathBuf::from(base).join("PowerSettingsExplorer");
            let _ = std::fs::create_dir_all(&dir);
            let log_path = dir.join("crash.log");
            let _ = std::fs::write(&log_path, &msg);
            msg.push_str(&match lang {
                i18n::Lang::Zh => format!("\n日志已保存到：\n{}", log_path.display()),
                _ => format!("\nLog saved to:\n{}", log_path.display()),
            });
        }
        #[cfg(windows)]
        unsafe {
            #[link(name = "user32")]
            extern "system" {
                fn MessageBoxW(
                    hwnd: isize,
                    text: *const u16,
                    caption: *const u16,
                    typ: u32,
                ) -> i32;
            }
            let caption = match lang {
                i18n::Lang::Zh => "电源设置资源管理器 — 错误",
                _ => "Power Settings Explorer — Error",
            };
            let text_w = win::wide::to_wide(&msg);
            let cap_w = win::wide::to_wide(caption);
            MessageBoxW(0, text_w.as_ptr(), cap_w.as_ptr(), 0x10 /* MB_ICONERROR */);
        }
    }));
}

fn main() {
    install_panic_hook();
    if !win::elevate::ensure_elevated_or_exit() {
        return;
    }
    win::ui::run();
}
