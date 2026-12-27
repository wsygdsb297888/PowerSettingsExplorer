//! UI language: Simplified Chinese, English, or Russian (strict — no mixing).

use std::fs;
use std::path::PathBuf;

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
pub enum Lang {
    Zh,
    En,
    Ru,
}

impl Lang {
    pub fn as_code(self) -> &'static str {
        match self {
            Lang::Zh => "zh-cn",
            Lang::En => "en",
            Lang::Ru => "ru",
        }
    }

    pub fn from_code(s: &str) -> Option<Self> {
        match s.trim().to_ascii_lowercase().as_str() {
            "zh" | "zh-cn" | "zh-hans" | "zh_cn" | "chinese" | "中文" | "简体中文" => Some(Lang::Zh),
            "en" | "eng" | "english" => Some(Lang::En),
            "ru" | "rus" | "russian" | "рус" => Some(Lang::Ru),
            _ => None,
        }
    }

    pub fn combo_index(self) -> usize {
        match self {
            Lang::Zh => 0,
            Lang::En => 1,
            Lang::Ru => 2,
        }
    }

    pub fn from_combo_index(i: isize) -> Option<Self> {
        match i {
            0 => Some(Lang::Zh),
            1 => Some(Lang::En),
            2 => Some(Lang::Ru),
            _ => None,
        }
    }
}

#[link(name = "kernel32")]
extern "system" {
    fn GetUserDefaultUILanguage() -> u16;
}

pub fn detect_system_lang() -> Lang {
    let langid = unsafe { GetUserDefaultUILanguage() };
    let primary = langid & 0x3FF;
    // LANG_CHINESE = 0x04, LANG_RUSSIAN = 0x19
    if primary == 0x04 {
        Lang::Zh
    } else if primary == 0x19 {
        Lang::Ru
    } else {
        Lang::En
    }
}

fn config_dir() -> Option<PathBuf> {
    let base = std::env::var_os("LOCALAPPDATA")?;
    let mut p = PathBuf::from(base);
    p.push("PowerSettingsExplorer");
    Some(p)
}

pub fn load_saved_lang() -> Option<Lang> {
    let mut path = config_dir()?;
    path.push("lang.txt");
    if let Ok(s) = fs::read_to_string(&path) {
        return Lang::from_code(&s);
    }
    // Migration from previous app folder name.
    let base = std::env::var_os("LOCALAPPDATA")?;
    let legacy = PathBuf::from(base)
        .join("PowerSettingsVisibility")
        .join("lang.txt");
    let s = fs::read_to_string(legacy).ok()?;
    Lang::from_code(&s)
}

pub fn save_lang(lang: Lang) {
    let Some(dir) = config_dir() else {
        return;
    };
    let _ = fs::create_dir_all(&dir);
    let path = dir.join("lang.txt");
    let _ = fs::write(path, lang.as_code());
}

pub fn initial_lang() -> Lang {
    load_saved_lang().unwrap_or_else(detect_system_lang)
}

pub struct UiText {
    pub window_title: &'static str,
    pub root_label: &'static str,
    pub loading: &'static str,
    pub pick_setting: &'static str,
    pub list_loaded: &'static str,
    pub vis_label: &'static str,
    pub vis_on: &'static str,
    pub vis_off: &'static str,
    pub vis_auto: &'static str,
    pub lang_label: &'static str,
    pub error_title: &'static str,
    pub registry_read_fail: &'static str,
    pub registry_write_fail: &'static str,
    pub richedit_fail: &'static str,
    pub elevate_fail: &'static str,
    pub elevate_caption: &'static str,
    pub section_purpose: &'static str,
    pub section_behavior: &'static str,
    pub section_practice: &'static str,
    pub section_in_group: &'static str,
    pub section_in_list: &'static str,
    pub section_where: &'static str,
    pub section_visibility: &'static str,
    pub no_catalog_body: &'static str,
    pub root_body: &'static str,
    pub group_fallback_hint: &'static str,
    pub group_body_fmt: &'static str, // {hint}, {count}
    pub unknown_item_body: &'static str,
    pub power_setting_fallback: &'static str,
    pub preset_label: &'static str,
    pub preset_apply: &'static str,
    pub preset_save: &'static str,
    pub preset_load: &'static str,
    pub preset_builtin_all_auto: &'static str,
    pub preset_builtin_catalog_on: &'static str,
    pub preset_builtin_essential: &'static str,
    pub preset_builtin_enthusiast: &'static str,
    pub preset_confirm: &'static str, // {count}
    pub preset_result: &'static str,   // {changed}, {errors}
    pub preset_save_title: &'static str,
    pub preset_load_title: &'static str,
    pub preset_filter: &'static str,
    pub preset_saved: &'static str,
    pub search_placeholder: &'static str,
    pub search_clear: &'static str,
    pub filter_all: &'static str,
    pub filter_on: &'static str,
    pub filter_off: &'static str,
    pub filter_auto: &'static str,
    pub filter_catalog: &'static str,
    pub expand_all: &'static str,
    pub collapse_all: &'static str,
    pub refresh_btn: &'static str,
    pub open_power_btn: &'static str,
    pub copy_guid_btn: &'static str,
    pub meta_group: &'static str,
    pub meta_guid: &'static str,
    pub meta_attrs: &'static str,
    pub meta_attrs_default: &'static str,
    pub meta_overview: &'static str, // {groups}, {settings}
    pub status_summary: &'static str, // {groups}, {settings}, {on}, {off}, {auto}
    pub status_filtered: &'static str, // {shown}, {total}
    pub status_changed: &'static str, // {name}, {mode}
    pub status_copied: &'static str, // {guid}
    pub status_refreshed: &'static str,
    pub no_matches: &'static str,
}

pub fn ui(lang: Lang) -> &'static UiText {
    match lang {
        Lang::Zh => &UI_ZH,
        Lang::Ru => &UI_RU,
        Lang::En => &UI_EN,
    }
}

static UI_ZH: UiText = UiText {
    window_title: "电源设置资源管理器",
    root_label: "电源设置",
    loading: "正在加载列表…",
    pick_setting: "请选择左侧的设置项",
    list_loaded: "列表已从 Windows 注册表加载。\n\n\
选择左侧的项目，右侧会显示分段说明以及可见性切换（显示 / 隐藏 / 自动）。",
    vis_label: "在高级电源设置中显示：",
    vis_on: "显示",
    vis_off: "隐藏",
    vis_auto: "自动",
    lang_label: "语言：",
    error_title: "错误",
    registry_read_fail: "无法从注册表读取电源设置（错误码 {code}）。\n请以管理员身份运行本程序。",
    registry_write_fail: "无法写入注册表（错误码 {code}）。\n需要管理员权限。",
    richedit_fail: "无法加载 riched20.dll（Rich Edit）。",
    elevate_fail: "修改设置可见性需要管理员权限。\n\
请确认 UAC 提示，或以管理员身份运行本程序。",
    elevate_caption: "电源设置资源管理器",
    section_purpose: "用途",
    section_behavior: "行为",
    section_practice: "实用建议",
    section_in_group: "本分组内容",
    section_in_list: "列表摘要",
    section_where: "在哪里设置“接通电源 / 使用电池”",
    section_visibility: "可见性",
    no_catalog_body: "这是什么设置\n\
内置目录暂未收录此 GUID 的详细说明。\n\n\
如何控制可见性\n\
你仍然可以在上方切换“显示 / 隐藏 / 自动”。它只改变该项目是否出现在 Windows 高级电源设置中，不会修改交流/直流数值。\n\n\
提示\n\
点击标题右侧的“复制 GUID”，可到微软文档或芯片厂商文档中进一步查询。",
    root_body: "这个程序做什么\n\
左侧树列出的是直接从 Windows 注册表读取的电源分组和设置项。你可以把隐藏的调优项显示出来，也可以把用不到的项目收起来。\n\n\
怎么用\n\
展开左侧任意分组并点击设置项，右侧会显示说明；上方“显示 / 隐藏 / 自动”按钮可一键切换可见性。\n\n\
三种模式\n\
• 显示 — 始终在 Windows 中显示该设置。\n\
• 隐藏 — 在高级电源设置中隐藏，但数值仍保留且继续生效。\n\
• 自动 — 恢复 Windows 默认行为（删除 Attributes 值）。\n\n\
什么时候生效\n\
点击顶部“电源选项”，重新打开高级电源设置窗口，即可看到变化。",
    group_fallback_hint: "Windows 系统电源设置分组。",
    group_body_fmt: "关于此分组\n\
{hint}\n\n\
包含内容\n\
该分组共有 {count} 个设置项。展开左侧并点击任意项目，可查看中文说明。\n\n\
注意\n\
“显示 / 隐藏 / 自动”仅作用于单个设置项，不能一键切换整个分组。批量修改请使用顶部预设。",
    unknown_item_body: "关于该项目\n\
此树节点不能直接配置。请展开它，或选择分组内的具体设置项。",
    power_setting_fallback: "电源设置",
    preset_label: "预设：",
    preset_apply: "应用",
    preset_save: "另存为…",
    preset_load: "加载…",
    preset_builtin_all_auto: "Windows 默认（全部自动）",
    preset_builtin_catalog_on: "已收录项目（显示）",
    preset_builtin_essential: "基础项目",
    preset_builtin_enthusiast: "进阶调优",
    preset_confirm: "将重新计算树中 {count} 个设置项的可见性。\n\
批量修改前建议先创建系统还原点。\n\n\
是否继续？",
    preset_result: "完成。\n已更改：{changed}。\n未变化：{skipped}。\n写入失败：{errors}。",
    preset_save_title: "保存预设",
    preset_load_title: "加载预设",
    preset_filter: "预设文件 (*.preset)",
    preset_saved: "预设已保存。",
    search_placeholder: "搜索设置项或 GUID…（Ctrl+F）",
    search_clear: "✕",
    filter_all: "全部",
    filter_on: "仅显示",
    filter_off: "仅隐藏",
    filter_auto: "仅自动",
    filter_catalog: "有中文说明",
    expand_all: "展开",
    collapse_all: "折叠",
    refresh_btn: "刷新",
    open_power_btn: "电源选项",
    copy_guid_btn: "复制 GUID",
    meta_group: "分组",
    meta_guid: "GUID",
    meta_attrs: "Attributes",
    meta_attrs_default: "未设置（默认）",
    meta_overview: "分组：{groups}  •  设置项：{settings}",
    status_summary: "分组：{groups}  •  设置项：{settings}  •  显示：{on}  •  隐藏：{off}  •  自动：{auto}",
    status_filtered: "显示 {shown} / {total}",
    status_changed: "“{name}” → {mode}",
    status_copied: "已复制 GUID：{guid}",
    status_refreshed: "已从注册表刷新列表",
    no_matches: "没有符合当前搜索或筛选条件的设置项。\n\n请尝试清空搜索框，或将筛选切换为“全部”。",
};

static UI_RU: UiText = UiText {
    window_title: "Power Settings Explorer",
    root_label: "Параметры электропитания",
    loading: "Загрузка списка…",
    pick_setting: "Выберите параметр слева",
    list_loaded: "Список загружен из реестра Windows.\n\n\
Выберите пункт слева — справа появятся описание блоками и селектор видимости (Вкл / Выкл / Авто).",
    vis_label: "Показ в доп. параметрах:",
    vis_on: "Вкл",
    vis_off: "Выкл",
    vis_auto: "Авто",
    lang_label: "Язык:",
    error_title: "Ошибка",
    registry_read_fail: "Не удалось прочитать параметры из реестра (код {code}).\nЗапустите программу от имени администратора.",
    registry_write_fail: "Не удалось записать в реестр (код {code}).\nНужен запуск от администратора.",
    richedit_fail: "Не удалось загрузить riched20.dll (Rich Edit).",
    elevate_fail: "Для изменения видимости параметров нужны права администратора.\n\
Подтвердите запрос UAC или запустите программу «От имени администратора».",
    elevate_caption: "Power Settings Explorer",
    section_purpose: "Назначение",
    section_behavior: "Поведение",
    section_practice: "На практике",
    section_in_group: "В этом разделе",
    section_in_list: "В этом списке",
    section_where: "Где задать «От сети» / «От батареи»",
    section_visibility: "Видимость",
    no_catalog_body: "Что это за параметр\n\
У этого параметра пока нет подробного описания в каталоге программы.\n\n\
Как управлять видимостью\n\
Вы всё равно можете переключить его режим выше — «Вкл», «Выкл» или «Авто». \
Изменяется только показ пункта в окне дополнительных параметров Windows, а не его числовое значение.\n\n\
Совет\n\
Если нужно узнать, за что отвечает пункт, скопируйте его GUID кнопкой справа от названия и поищите по нему в документации.",
    root_body: "О программе\n\
Слева показаны реальные разделы и параметры из реестра Windows. Здесь можно быстро включить скрытые настройки или убрать лишние из окна «Дополнительные параметры электропитания».\n\n\
Как пользоваться\n\
Откройте любой раздел в дереве и выберите нужный параметр. Справа появится его описание, а над ним — переключатель видимости: «Вкл», «Выкл» или «Авто».\n\n\
Что означают режимы\n\
• Вкл — параметр всегда отображается в Windows.\n\
• Выкл — параметр скрыт, но сама настройка остаётся рабочей.\n\
• Авто — стандартное поведение Windows (удаляется значение Attributes).\n\n\
После изменений\n\
Нажмите «Электропитание» на верхней панели и заново откройте окно дополнительных параметров схемы — изменения появятся сразу.",
    group_fallback_hint: "Группа системных параметров электропитания Windows.",
    group_body_fmt: "О разделе\n\
{hint}\n\n\
Содержимое\n\
В этом разделе найдено параметров: {count}. Раскройте его в дереве слева и выберите любой пункт — справа появится подробное описание.\n\n\
Важно\n\
Переключатель видимости «Вкл / Выкл / Авто» работает только для отдельных параметров внутри раздела, но не для всей группы сразу. Для массовых изменений используйте пресеты сверху.",
    unknown_item_body: "О пункте\n\
Этот элемент дерева нельзя настроить напрямую. Раскройте его или выберите конкретный параметр внутри раздела.",
    power_setting_fallback: "Параметр электропитания",
    preset_label: "Пресет:",
    preset_apply: "Применить",
    preset_save: "Сохранить…",
    preset_load: "Загрузить…",
    preset_builtin_all_auto: "Как Windows (Авто везде)",
    preset_builtin_catalog_on: "Документированные (вкл.)",
    preset_builtin_essential: "Базовые разделы",
    preset_builtin_enthusiast: "Энтузиаст",
    preset_confirm: "Будет пересчитана видимость для {count} параметров в дереве.\n\
Перед массовым изменением рекомендуется точка восстановления.\n\n\
Продолжить?",
    preset_result: "Готово.\nИзменено: {changed}.\nБез изменений: {skipped}.\nОшибок записи: {errors}.",
    preset_save_title: "Сохранить пресет",
    preset_load_title: "Загрузить пресет",
    preset_filter: "Пресеты (*.preset)",
    preset_saved: "Пресет сохранён.",
    search_placeholder: "Поиск параметров или GUID… (Ctrl+F)",
    search_clear: "✕",
    filter_all: "Все",
    filter_on: "Только Вкл",
    filter_off: "Только Выкл",
    filter_auto: "Только Авто",
    filter_catalog: "С описанием",
    expand_all: "Развернуть",
    collapse_all: "Свернуть",
    refresh_btn: "Обновить",
    open_power_btn: "Электропитание",
    copy_guid_btn: "Копировать GUID",
    meta_group: "Раздел",
    meta_guid: "GUID",
    meta_attrs: "Attributes",
    meta_attrs_default: "нет (по умолчанию)",
    meta_overview: "Разделов: {groups}  •  Параметров: {settings}",
    status_summary: "Разделов: {groups}  •  Параметров: {settings}  •  Вкл: {on}  •  Выкл: {off}  •  Авто: {auto}",
    status_filtered: "Найдено: {shown} из {total}",
    status_changed: "«{name}» → {mode}",
    status_copied: "GUID скопирован: {guid}",
    status_refreshed: "Список обновлён из реестра",
    no_matches: "Нет совпадений по текущему фильтру или запросу.\n\nПопробуйте изменить строку поиска или выбрать фильтр «Все».",
};

static UI_EN: UiText = UiText {
    window_title: "Power Settings Explorer",
    root_label: "Power options",
    loading: "Loading list…",
    pick_setting: "Select a setting on the left",
    list_loaded: "The list was loaded from the Windows registry.\n\n\
Select an item on the left — a sectioned description and the visibility selector (On / Off / Auto) appear on the right.",
    vis_label: "Show in advanced settings:",
    vis_on: "On",
    vis_off: "Off",
    vis_auto: "Auto",
    lang_label: "Language:",
    error_title: "Error",
    registry_read_fail: "Failed to read power settings from the registry (code {code}).\nRun the program as administrator.",
    registry_write_fail: "Failed to write to the registry (code {code}).\nAdministrator rights are required.",
    richedit_fail: "Failed to load riched20.dll (Rich Edit).",
    elevate_fail: "Administrator rights are required to change setting visibility.\n\
Approve the UAC prompt or run the program as administrator.",
    elevate_caption: "Power Settings Explorer",
    section_purpose: "Purpose",
    section_behavior: "Behavior",
    section_practice: "In practice",
    section_in_group: "In this section",
    section_in_list: "In this list",
    section_where: "Where to set On battery / Plugged in",
    section_visibility: "Visibility",
    no_catalog_body: "What this setting is\n\
We don't have a curated description for this GUID in the built-in catalog yet.\n\n\
Visibility\n\
You can still toggle it between On, Off, and Auto above. Only its visibility in Windows Advanced power settings changes — its actual AC/DC values are never touched.\n\n\
Tip\n\
Use \"Copy GUID\" above if you'd like to look up technical documentation for this setting.",
    root_body: "What this app does\n\
The tree on the left lists real power sections and settings straight from your Windows registry. You can reveal hidden tuning options or declutter the Advanced power settings dialog.\n\n\
How to use\n\
Expand any section on the left and click a setting. Its description appears here, and the On / Off / Auto buttons right above let you change visibility in a single click.\n\n\
Visibility modes\n\
• On — always show the setting in Windows.\n\
• Off — hide it from the dialog without changing its value.\n\
• Auto — restore Windows default behavior (removes Attributes).\n\n\
Seeing your changes\n\
Click \"Power Options\" in the top toolbar and reopen the advanced settings window to see the updated list immediately.",
    group_fallback_hint: "A group of system power settings in Windows.",
    group_body_fmt: "About this section\n\
{hint}\n\n\
What's inside\n\
There are {count} settings in this section. Expand it on the left and click any item to read what it does.\n\n\
Good to know\n\
The On / Off / Auto buttons apply to individual settings rather than whole sections. To update many settings at once, use Presets in the top toolbar.",
    unknown_item_body: "About this item\n\
This tree item isn't directly configurable. Expand it or pick an individual setting inside a section.",
    power_setting_fallback: "Power setting",
    preset_label: "Preset:",
    preset_apply: "Apply",
    preset_save: "Save as…",
    preset_load: "Load…",
    preset_builtin_all_auto: "Windows default (Auto all)",
    preset_builtin_catalog_on: "Documented (show catalog)",
    preset_builtin_essential: "Essentials",
    preset_builtin_enthusiast: "Enthusiast",
    preset_confirm: "Visibility will be updated for {count} settings in the tree.\n\
Consider a restore point before bulk changes.\n\n\
Continue?",
    preset_result: "Done.\nChanged: {changed}.\nUnchanged: {skipped}.\nWrite errors: {errors}.",
    preset_save_title: "Save preset",
    preset_load_title: "Load preset",
    preset_filter: "Presets (*.preset)",
    preset_saved: "Preset saved.",
    search_placeholder: "Search settings or GUID… (Ctrl+F)",
    search_clear: "✕",
    filter_all: "All",
    filter_on: "On only",
    filter_off: "Off only",
    filter_auto: "Auto only",
    filter_catalog: "Documented",
    expand_all: "Expand",
    collapse_all: "Collapse",
    refresh_btn: "Refresh",
    open_power_btn: "Power Options",
    copy_guid_btn: "Copy GUID",
    meta_group: "Section",
    meta_guid: "GUID",
    meta_attrs: "Attributes",
    meta_attrs_default: "none (default)",
    meta_overview: "Sections: {groups}  •  Settings: {settings}",
    status_summary: "Sections: {groups}  •  Settings: {settings}  •  On: {on}  •  Off: {off}  •  Auto: {auto}",
    status_filtered: "Showing: {shown} of {total}",
    status_changed: "\"{name}\" → {mode}",
    status_copied: "GUID copied: {guid}",
    status_refreshed: "Refreshed from registry",
    no_matches: "No settings match the current search or filter.\n\nTry clearing the search box or switching the filter to \"All\".",
};

pub fn is_section_header(lang: Lang, line: &str) -> bool {
    let t = line.trim();
    let u = ui(lang);
    t == u.section_purpose
        || t == u.section_behavior
        || t == u.section_practice
        || t == u.section_in_group
        || t == u.section_in_list
        || t.starts_with(u.section_where)
        || t.starts_with(u.section_visibility)
        || t.starts_with("Видимость")
        || t.starts_with("Visibility")
        || t.starts_with("Где задать")
        || t.starts_with("Where to set")
        || matches!(
            t,
            "这个程序做什么"
                | "怎么用"
                | "三种模式"
                | "什么时候生效"
                | "关于此分组"
                | "包含内容"
                | "注意"
                | "关于该项目"
                | "这是什么设置"
                | "如何控制可见性"
                | "提示"
                | "О программе"
                | "Как пользоваться"
                | "Что означают режимы"
                | "После изменений"
                | "О разделе"
                | "Содержимое"
                | "Важно"
                | "О пункте"
                | "Что это за параметр"
                | "Как управлять видимостью"
                | "Совет"
                | "What this app does"
                | "How to use"
                | "Visibility modes"
                | "Seeing your changes"
                | "About this section"
                | "What's inside"
                | "Good to know"
                | "About this item"
                | "What this setting is"
                | "Tip"
        )
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn lang_codes_and_combo_roundtrip() {
        for lang in [Lang::Zh, Lang::En, Lang::Ru] {
            assert_eq!(Lang::from_code(lang.as_code()), Some(lang));
            assert_eq!(Lang::from_combo_index(lang.combo_index() as isize), Some(lang));
        }
    }

    #[test]
    fn chinese_catalog_is_complete() {
        assert!(!crate::power::catalog::ENTRIES.is_empty());
        for e in crate::power::catalog::ENTRIES {
            let title = e.title(Lang::Zh);
            let body = e.body(Lang::Zh);
            assert!(!title.trim().is_empty(), "empty zh title for {}", e.guid);
            assert!(body.contains("用途"), "missing 用途 for {}", e.guid);
            assert!(body.contains("实用建议"), "missing 实用建议 for {}", e.guid);
            assert_ne!(body, e.body(Lang::En), "zh body fell back to English for {}", e.guid);
        }
    }

    #[test]
    fn chinese_section_headers_detected() {
        assert!(is_section_header(Lang::Zh, "用途"));
        assert!(is_section_header(Lang::Zh, "实用建议"));
        assert!(!is_section_header(Lang::Zh, "Processor"));
    }
}
