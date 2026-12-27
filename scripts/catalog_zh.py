# -*- coding: utf-8 -*-
"""简体中文标题与说明生成（供 generate_catalog.py 调用）。"""

from __future__ import annotations

import re

SUBGROUP_ZH = {
    "fea3413e-7e05-4911-9a71-700331f1c294": "常规",
    "0012ee47-9041-4b5d-9b77-535fba8b1442": "硬盘",
    "238c9fa8-0aad-41ed-83f4-97be242c8f20": "睡眠",
    "2a737441-1930-4402-8d77-b2bebba308a3": "USB",
    "2e601130-5351-4d9d-8e04-252966bad054": "空闲弹性",
    "4f971e89-eebd-4455-a8de-9e59040e7347": "电源按钮和盖子",
    "501a4d13-42af-4429-9fd1-a8218c268e20": "PCI Express",
    "54533251-82be-4824-96c1-47b60b740d00": "处理器",
    "7516b95f-f776-4464-8c53-06167f40cc99": "显示",
    "e73a048d-bf27-4f12-9731-8b2076e8891f": "电池",
    "9596fb26-9850-41fd-ac3e-f7c3c00afd4b": "多媒体设置",
    "de830923-a562-41af-a086-e3a2c6bad2da": "节能",
    "8619b916-e004-4dd8-9b66-dae86f806698": "感知存在电源策略",
    "48672f38-7a9a-4bb2-8bf8-3d85be19de4e": "中断引导",
    "44f3beca-a7c0-460e-9df2-bb8b99e0cba6": "Intel 显卡",
    "5fb4938d-1ee8-4b0f-9a3c-5036b0ab995c": "显卡",
}

# 非处理器项目的标题（Windows 英文名 → 中文名）
TITLE_ZH = {
    "ahci link power management - hipm/dipm": "AHCI 链路电源管理 - HIPM/DIPM",
    "maximum power level": "最大功率等级",
    "harddisk power down timeout": "硬盘关闭超时",
    "hard disk burst ignore time": "硬盘突发忽略时间",
    "secondary nvme idle timeout": "副 NVMe 空闲超时",
    "primary nvme idle timeout": "主 NVMe 空闲超时",
    "ahci link power management - adaptive": "AHCI 链路电源管理 - 自适应",
    "secondary nvme power state transition latency tolerance": "副 NVMe 电源状态转换延迟容忍",
    "nvme noppme": "NVMe 非运行电源状态许可（NOPPME）",
    "primary nvme power state transition latency tolerance": "主 NVMe 电源状态转换延迟容忍",
    "timersettingname": "OEM 计时器设置",
    "powersettingname": "OEM 电源设置",
    "lock console when system wakes": "系统唤醒时锁定控制台",
    "legacy rtc mitigations": "旧版 RTC 缓解策略",
    "allow away mode policy": "允许离开模式策略",
    "system standby timeout": "系统待机超时",
    "system unattended sleep timeout": "系统无人值守睡眠超时",
    "system fasts4 support": "系统 FastS4 支持",
    "system hibernation timeout": "系统休眠超时",
    "allow system required policy": "允许“系统必需”电源请求",
    "allow standby states": "允许待机状态",
    "allow automatic wake from sleep": "允许从睡眠自动唤醒",
    "allow sleep with remote opens": "允许远程打开文件时进入睡眠",
    "power scheme personality": "电源方案类型",
    "hub selective suspend timeout": "USB 集线器选择性暂停超时",
    "usbpower selsupname": "USB 选择性暂停",
    "usbpowerselsupname": "USB 选择性暂停",
    "setting ioc on all tds": "所有 TD 设置完成中断（IOC）",
    "usb 3 link power mangement": "USB 3 链路电源管理",
    "execution required power request timeout": "“需要执行”电源请求超时",
    "io coalescing timeout": "I/O 合并超时",
    "processor idle resiliency timer resolution": "处理器空闲弹性计时器精度",
    "specifies deep sleep": "指定深度睡眠",
    "intel(r) graphics power plan": "Intel 显卡电源计划",
    "interrupt steering mode": "中断引导模式",
    "interrupt steering target load for each processor": "每个处理器的中断引导目标负载",
    "unparked time trigger": "未停放时间触发",
    "lid-close action": "合盖操作",
    "power button action": "电源按钮操作",
    "enable forced shutdown": "启用强制关机",
    "sleep button action": "睡眠按钮操作",
    "lid open action": "开盖操作",
    "user interface sleep button action": "界面睡眠按钮操作",
    "device idle policy": "设备空闲策略",
    "link state power management": "链路状态电源管理",
    "gpu preference policy": "GPU 偏好策略",
    "disconnected standby mode": "断开连接待机模式",
    "dim display after": "显示器变暗超时",
    "video power down timeout": "关闭显示器超时",
    "advanced color quality bias": "高级颜色质量倾向",
    "console lock display off timeout": "锁屏后关闭显示器超时",
    "enable adaptive powerdown timeout.": "启用自适应关闭显示器超时",
    "allow display required policy": "允许“显示必需”电源请求",
    "display brightness": "显示亮度",
    "display dim brightness": "显示器变暗亮度",
    "enable adaptive brightness": "启用自适应亮度",
    "standby reserve time": "待机预留时间",
    "non-sensor input presence timeout": "无传感器输入存在超时",
    "standby budget grace period": "待机预算宽限期",
    "user presence prediction mode": "用户存在预测模式",
    "standby budget percent": "待机预算百分比",
    "standby reserve grace period": "待机预留宽限期",
    "when sharing media": "共享媒体时",
    "video playback quality bias": "视频播放质量倾向",
    "when playing video": "播放视频时",
    "display brightness weight": "显示亮度权重",
    "energy saver policy": "节能策略",
    "charge level": "电池电量",
    "critical battery notification": "严重低电量通知",
    "first low battery alarm action": "第一次低电量警报操作",
    "low battery warning trip point": "低电量警告触发点",
    "first power trip point": "第一个电量触发点",
    "low battery notification": "低电量通知",
    "second low battery alarm action": "第二次低电量警报操作",
    "reserve battery warning trip point": "备用电池警告触发点",
    "networking connectivity in standby": "待机时的网络连接",
}

# 处理器项目的基准标题（已去掉 E 核后缀）
PROC_TITLE_ZH = {
    "processor performance increase threshold": "处理器性能提升阈值",
    "processor performance decrease threshold": "处理器性能降低阈值",
    "processor performance core parking min cores": "核心停放最小核心数",
    "initial performance when unparked": "解除停放时的初始性能",
    "processor performance core parking concurrency threshold": "核心停放并发阈值",
    "processor performance core parking increase time": "核心停放增加时间",
    "processor energy performance preference policy": "处理器能量性能偏好策略（EPP）",
    "allow throttle states": "允许节流状态",
    "processor performance increase time": "处理器性能提升时间",
    "processor performance decrease policy": "处理器性能降低策略",
    "processor performance core parking parked performance state": "停放核心的性能状态",
    "processor performance boost policy": "处理器性能加速策略",
    "processor performance increase policy": "处理器性能提升策略",
    "processor idle demote threshold": "处理器空闲降级阈值",
    "processor performance core parking distribution threshold": "核心停放分配阈值",
    "processor performance time check interval": "处理器性能检查间隔",
    "processor duty cycling": "处理器占空比控制",
    "processor idle disable": "禁用处理器空闲状态",
    "latency sensitivity hint min unparked cores/packages": "延迟敏感提示：最少未停放核心/封装数",
    "latency sensitivity hint processor performance": "延迟敏感提示：处理器性能",
    "processor idle threshold scaling": "处理器空闲阈值缩放",
    "processor performance core parking decrease policy": "核心停放减少策略",
    "maximum processor frequency": "最大处理器频率",
    "processor idle promote threshold": "处理器空闲提升阈值",
    "processor performance history count": "处理器性能历史计数",
    "processor performance decrease time": "处理器性能降低时间",
    "heterogeneous policy in effect": "当前生效的异类策略",
    "lower bound for processor performance throttling": "处理器性能节流下限",
    "processor performance autonomous mode": "处理器性能自主模式",
    "heterogeneous thread scheduling policy": "异类线程调度策略",
    "processor performance core parking over utilization threshold": "核心停放过度利用率阈值",
    "system cooling policy": "系统散热策略",
    "processor performance core parking soft park latency": "核心停放软停泊延迟",
    "processor idle state maximum": "处理器最大空闲状态",
    "processor performance boost mode": "处理器性能加速模式（睿频）",
    "processor idle time check": "处理器空闲检查间隔",
    "processor performance core parking increase policy": "核心停放增加策略",
    "processor autonomous activity window": "处理器自主活动窗口",
    "processor performance core parking decrease time": "核心停放减少时间",
    "processor performance core parking utility distribution": "核心停放利用率分布",
    "processor performance core parking max cores": "核心停放最大核心数",
    "processor performance core parking concurrency headroom threshold": "核心停放并发余量阈值",
    "processor performance level increase threshold for processor power efficiency class 1 processor count increase": "增加 E 核数量时的性能等级提升阈值",
    "processor performance level decrease threshold for processor power efficiency class 1 processor count decrease": "减少 E 核数量时的性能等级降低阈值",
    "heterogeneous short running thread scheduling policy": "短线程异类调度策略",
    "upper bound for processor performance throttling": "处理器性能节流上限",
    "initial performance for processor power efficiency class 1 when unparked": "未停放时能效等级 1 的初始性能",
    "a floor performance for processor power efficiency class 0 when there are processor power efficiency class 1 processors unparked": "存在未停放 E 核时 P 核（能效等级 0）的性能下限",
}


def _norm(en: str) -> str:
    return re.sub(r"^[-\d;,]+", "", en or "").strip().lower()


def _strip_e_suffix(name: str) -> tuple[str, bool]:
    s = name.strip().rstrip(".").lower()
    suffix = " for processor power efficiency class 1"
    if s.endswith(suffix):
        return s[: -len(suffix)].strip(), True
    return s, False


def title_zh(en: str, guid: str, is_processor: bool) -> str:
    raw = re.sub(r"^[-\d;,]+", "", en or "").strip()
    low = _norm(raw)
    if not raw:
        return f"OEM 设置（{guid[:8]}…）"
    if re.fullmatch(r"setting \([0-9a-f]{8}…\)", low):
        return f"OEM 设置（{guid[:8]}…）"
    if is_processor:
        base, e_core = _strip_e_suffix(low)
        if base in PROC_TITLE_ZH:
            t = PROC_TITLE_ZH[base]
            return f"{t}（能效等级 1 / E 核）" if e_core else t
        if low == "initial performance for processor power efficiency class 1 when unparked":
            return PROC_TITLE_ZH["initial performance for processor power efficiency class 1 when unparked"]
        if low.startswith("a floor performance for processor power efficiency class 0"):
            return PROC_TITLE_ZH["a floor performance for processor power efficiency class 0 when there are processor power efficiency class 1 processors unparked"]
        return raw
    if low in TITLE_ZH:
        return TITLE_ZH[low]
    if low == "usbpower selsupname" or low == "usbpowerselsupname":
        return "USB 选择性暂停"
    return raw


# 分组通用兜底
_FALLBACK = {
    "硬盘": ("硬盘相关的空闲节能、链路电源管理和功耗上限设置。", "调整后会影响硬盘在不活跃时的功耗与唤醒延迟。", "优先只改动你确知有问题的项；修改前记录原始值。"),
    "睡眠": ("控制睡眠、休眠、待机状态以及唤醒行为。", "决定系统何时进入或退出低功耗状态，以及哪些设备可以唤醒它。", "短时间离开可用睡眠；长时间不用用休眠；调试唤醒问题时逐项排查。"),
    "USB": ("USB 设备与集线器的选择性暂停和链路省电策略。", "较激进的省电可能让鼠标、键盘或移动硬盘从待机恢复变慢。", "若外设偶发掉线，可先把对应超时调大或关闭选择性暂停再测试。"),
    "空闲弹性": ("Windows 的空闲弹性与 I/O 合并策略，用于平衡后台活动与响应速度。", "决定处理器空闲和 I/O 合并的激进程度，通常由系统自动管理。", "没有具体排障目标时建议保持默认。"),
    "电源按钮和盖子": ("决定按下电源键、睡眠键以及合盖/开盖时执行的动作。", "可以选择睡眠、休眠、关机、不采取操作等。", "笔记本合盖推荐睡眠或休眠；外接显示器使用时常用“不采取操作”。"),
    "PCI Express": ("PCIe 设备的链路状态电源管理（ASPM）。", "更省电的设置降低空闲功耗，但可能增加显卡或 NVMe 的唤醒延迟。", "若出现显卡掉驱动或 NVMe 卡顿，可尝试关闭或降低节能级别。"),
    "显示": ("显示器的亮度、超时关闭、锁屏显示与自适应亮度设置。", "决定屏幕变暗、关闭及锁屏后熄灭的时间，直接影响电池续航和观感。", "笔记本使用电池时建议缩短关闭时间；OLED 屏幕可适当缩短常亮时间。"),
    "电池": ("电池电量告警、触发点和严重低电量时的操作。", "当电量低于阈值时通知用户或执行睡眠、休眠、关机等动作。", "建议保留低电量告警和自动休眠，避免深度放电损伤电池。"),
    "多媒体设置": ("播放视频、音乐或共享媒体时的电源行为。", "可以决定播放媒体时是否阻止显示器关闭或阻止进入睡眠。", "看视频时若希望不中断播放，可设置为“阻止空闲进入睡眠”。"),
    "节能": ("Windows 节能模式的触发条件、电量阈值与亮度调整策略。", "电量较低或开启节能后，系统会降低屏幕亮度并限制后台活动。", "想延长续航可开启；接电高性能使用时通常不需要激进节能。"),
    "中断引导": ("将硬件中断（IRQ）分配到不同 CPU 核心的策略。", "目标是通过均衡中断负载减少单核瓶颈，对延迟敏感游戏可能略有帮助。", "只有确认存在中断单核瓶颈时再调整，默认自动通常最稳。"),
    "Intel 显卡": ("Intel 核芯显卡的电源计划（最长续航、平衡、最高性能等）。", "影响核显的频率与功耗策略，也会影响笔记本整体续航和发热。", "电池下选最长续航，接电或接独显直连时可选最高性能。"),
    "显卡": ("OEM 或显卡驱动提供的扩展电源策略。", "通常由显卡驱动和厂商控制，不同机型差异很大。", "没有厂商文档时不要随意修改。"),
    "感知存在电源策略": ("基于用户存在检测的待机与唤醒策略（需要硬件支持）。", "当传感器检测到用户离开或回来时，系统会调整待机与唤醒行为。", "仅当设备支持存在检测且该功能异常时再调整。"),
    "常规": ("电源方案中没有单独归类的通用行为设置。", "涵盖唤醒锁定、待机网络连接、电源方案类型等。", "修改前确认项目含义，避免影响唤醒和锁屏行为。"),
}


# 精确中文说明：英文名小写 → (用途, 行为, 实用建议)
DETAIL_ZH = {
    "ahci link power management - hipm/dipm": (
        "控制 SATA 链路的 HIPM/DIPM 省电模式。",
        "HIPM 由主机发起链路低功耗，DIPM 由硬盘主动请求进入低功耗；Active 响应更快，Lowest 更省电但唤醒延迟更高。",
        "SSD 随机读写频繁时，接通电源不建议拉到最省电；使用电池可选择适中的节能级别。",
    ),
    "maximum power level": (
        "设置硬盘在电源策略下的最高功率/性能上限。",
        "上限越低，峰值功耗和控制器发热越小；上限越高，高负载下越接近满性能。",
        "只有确认 NVMe/HDD 在薄机身里过热降速时才需要调整。",
    ),
    "harddisk power down timeout": (
        "设置机械硬盘闲置多少秒后停止主轴（关闭硬盘）。",
        "超时后硬盘停转以省电降噪，再次访问需要等待主轴启动，机械盘上会明显感觉到延迟。",
        "纯 SSD 机器上通常无影响；混合盘/机械盘使用电池时不要把超时设得太短。",
    ),
    "hard disk burst ignore time": (
        "硬盘活动突发后忽略空闲计时器的一段时间。",
        "避免短促的小 I/O（索引、后台任务）让硬盘刚停转又马上唤醒；数值越大越少启停，数值越小越省电。",
        "如果机械硬盘频繁启停，可适当增大使用电池时的忽略时间。",
    ),
    "secondary nvme idle timeout": (
        "第二个（非系统）NVMe 硬盘的空闲超时时间。",
        "与主 NVMe 类似，但只作用于第二块硬盘，方便在不影响系统盘的情况下更积极省电。",
        "如果第二块 NVMe 是仓库盘，使用电池时可设较短空闲超时。",
    ),
    "primary nvme idle timeout": (
        "主 NVMe（系统盘）空闲多久后进入更深层节能状态。",
        "超时越短越省电，但从深层节能唤醒可能给首次 I/O 增加微小延迟。",
        "系统盘读写频繁时接通电源可保留较长超时；使用电池可缩短。",
    ),
    "ahci link power management - adaptive": (
        "自适应 AHCI 链路电源管理。",
        "系统根据近期磁盘活动自动调整 HIPM/DIPM 激进程度：忙时保持链路活跃，闲时逐步加深省电。",
        "如果闲置后首次读取偶发卡顿，可先放宽使用电池时的节能级别。",
    ),
    "secondary nvme power state transition latency tolerance": (
        "允许副 NVMe 从低功耗状态恢复时的延迟容忍度。",
        "容忍度越高，硬盘可进入更深节能状态；但首次访问的等待可能更长。",
        "副盘很少访问时，使用电池可设较高容忍度。",
    ),
    "nvme noppme": (
        "控制 NVMe 的非运行电源状态许可模式（NOPPME）。",
        "决定硬盘能否在总线或系统空闲时进入非运行电源状态，较严格的策略可能让硬盘保持更活跃。",
        "属于底层调优，没有明确唤醒延迟问题时建议保持默认。",
    ),
    "primary nvme power state transition latency tolerance": (
        "允许主 NVMe 从低功耗状态恢复时的延迟容忍度。",
        "容忍度越高越省电，但系统盘首次响应可能变慢。",
        "系统盘建议保守设置，避免为了省电造成日常卡顿。",
    ),
    "lock console when system wakes": (
        "系统从睡眠/待机唤醒时是否锁定控制台。",
        "启用后唤醒会回到锁屏界面，需要重新登录；关闭后可能直接回到桌面。",
        "公共或办公环境建议启用；在家使用且嫌麻烦可以关闭。",
    ),
    "legacy rtc mitigations": (
        "旧版实时时钟（RTC）相关缓解策略。",
        "用于兼容旧平台或旧驱动在睡眠/唤醒时对 RTC 行为的处理。",
        "除非遇到唤醒异常或时间错乱，否则保持默认。",
    ),
    "allow away mode policy": (
        "是否允许“离开模式”策略。",
        "离开模式允许系统在看似睡眠时继续执行录屏、下载等任务，同时关闭显示器和声音。",
        "需要后台挂机又不想屏幕常亮时可启用；普通笔记本建议关闭以免误耗电。",
    ),
    "system standby timeout": (
        "系统进入待机（睡眠）前的空闲超时。",
        "在指定时间内没有活动后进入睡眠，时间越短越省电，但更频繁中断任务。",
        "笔记本使用电池时可设为 5–15 分钟；接通电源可按需延长。",
    ),
    "system unattended sleep timeout": (
        "系统在无人值守状态下进入睡眠的超时。",
        "通常用于系统自动唤醒后没有用户操作时，再次回到睡眠的等待时间。",
        "如果希望自动唤醒后保持唤醒，可适当增大或设为 0。",
    ),
    "system fasts4 support": (
        "是否支持快速 S4（休眠）路径。",
        "影响混合睡眠/休眠状态下的快速恢复能力，具体行为依赖固件和平台支持。",
        "没有休眠问题时保持默认，不要为了加速启动随意关闭。",
    ),
    "system hibernation timeout": (
        "系统进入休眠（S4）前的空闲超时。",
        "休眠会把内存写入磁盘并完全断电，恢复后回到原工作状态。",
        "长时间离开时可用休眠省电；确保系统盘有足够空间存放 hiberfil.sys。",
    ),
    "allow system required policy": (
        "是否允许应用/驱动持有“系统必需”电源请求。",
        "这类请求可以阻止系统自动睡眠，例如正在播放音频或执行关键任务。",
        "如果系统莫名不睡眠，可检查是哪个程序在持有此类请求，而不是直接禁用策略。",
    ),
    "allow standby states": (
        "允许系统使用哪些待机状态（如 S1/S2/S3）。",
        "控制 Windows 可进入的睡眠深度；现代待机（S0ix）平台通常由固件决定。",
        "除非排查唤醒或睡眠故障，否则保持 Windows 默认即可。",
    ),
    "allow automatic wake from sleep": (
        "是否允许设备或计划任务自动将系统从睡眠中唤醒。",
        "启用后，定时任务、网络唤醒等可以唤醒电脑；关闭则只能手动唤醒。",
        "如果电脑半夜自动亮屏，可关闭此项并检查“唤醒定时器”。",
    ),
    "allow sleep with remote opens": (
        "存在远程打开的文件时是否允许进入睡眠。",
        "启用后即使有网络共享文件被打开，系统仍可能睡眠；关闭可避免远程访问中断。",
        "当共享目录时有人报错，可关闭此项。",
    ),
    "power scheme personality": (
        "电源方案类型/个性设置（通常为平衡、节能或高性能）。",
        "影响系统对性能与功耗的总体倾向，可能随显卡驱动或 OEM 工具切换。",
        "联想等 OEM 机器上可能由厂商工具接管，建议与当前模式保持一致。",
    ),
    "hub selective suspend timeout": (
        "USB 集线器空闲多少秒后进入选择性暂停。",
        "超时越短越省电，但部分外设从深度暂停恢复时可能掉线或需要重新插拔。",
        "使用电池时鼠标/键盘偶发断连，可把此值调大。",
    ),
    "usbpower selsupname": (
        "USB 选择性暂停的开关。",
        "启用后系统可单独暂停空闲的 USB 端口以省电，设备仍然保持连接。",
        "外设频繁掉线时先尝试禁用；对续航敏感且设备稳定时可启用。",
    ),
    "usbpowerselsupname": (
        "USB 选择性暂停的开关。",
        "启用后系统可单独暂停空闲的 USB 端口以省电，设备仍然保持连接。",
        "外设频繁掉线时先尝试禁用；对续航敏感且设备稳定时可启用。",
    ),
    "setting ioc on all tds": (
        "是否在所有传输描述符（TD）上设置完成中断（IOC）。",
        "影响 USB 控制器处理完成中断的频率，可能改变 CPU 占用与传输延迟。",
        "属于底层 USB 调优，除非排查特定控制器问题，否则保持默认。",
    ),
    "usb 3 link power mangement": (
        "USB 3 链路的电源管理级别。",
        "更积极的省电会降低空闲功耗，但可能增加外设唤醒延迟或导致兼容性问题。",
        "USB 3 移动硬盘或采集卡不稳时，可先关闭或降低节能级别。",
    ),
    "execution required power request timeout": (
        "“需要执行”电源请求的超时时间。",
        "当进程或驱动声明需要继续执行时，系统会在一段时间内保持活跃，超时后请求失效。",
        "后台任务被错误挂起时可检查此值，通常保持默认。",
    ),
    "io coalescing timeout": (
        "I/O 合并的超时窗口。",
        "系统会把短时间内的 I/O 请求合并处理以减少唤醒和功耗，窗口越大越省电但可能增加延迟。",
        "对延迟敏感的工作负载可保持较短超时，普通办公可默认。",
    ),
    "processor idle resiliency timer resolution": (
        "处理器空闲弹性计时器的精度。",
        "决定系统统计和调整空闲弹性的时间粒度，过细会增加唤醒开销。",
        "一般保持默认。",
    ),
    "specifies deep sleep": (
        "指定平台是否使用深度睡眠状态。",
        "由固件和平台支持情况决定，影响待机功耗与唤醒速度。",
        "除非厂商文档明确要求，否则不要修改。",
    ),
    "intel(r) graphics power plan": (
        "Intel 核芯显卡的电源计划。",
        "可选最长电池续航、平衡、最高性能等，影响核显频率和整机功耗。",
        "电池下选最长续航，接通电源或需要核显性能时选最高性能。",
    ),
    "interrupt steering mode": (
        "硬件中断在多个 CPU 核心之间的引导/分配模式。",
        "可让中断分散到多个核心，或按负载动态引导，以降低单核瓶颈。",
        "无明确中断瓶颈时使用默认；有一定经验后再尝试绑定核心。",
    ),
    "interrupt steering target load for each processor": (
        "每个处理器接收中断引导的目标负载。",
        "系统会尽量把中断引导到接近该负载的核心，避免某些核心过载。",
        "只有确认中断集中在少数核心时才需要微调，通常保持默认。",
    ),
    "unparked time trigger": (
        "触发解除核心停放的时间条件。",
        "当未停放核心运行时间达到阈值时，系统会重新评估核心停放状态。",
        "普通用户保持默认即可，核心停放相关调优建议一次只改一项。",
    ),
    "lid-close action": (
        "笔记本合上盖子时执行的操作。",
        "可以选择不采取操作、睡眠、休眠、关机或关闭显示器。",
        "外接显示器当主机用时通常选“不采取操作”；随身携带时选睡眠或休眠。",
    ),
    "power button action": (
        "按下电源按钮时执行的操作。",
        "可选择睡眠、休眠、关机、关闭显示器或不采取操作。",
        "建议设为睡眠或休眠，避免误触直接关机。",
    ),
    "enable forced shutdown": (
        "关机时是否强制结束仍在运行的进程。",
        "启用后，关机流程可能更快，但未保存的数据有丢失风险。",
        "日常建议关闭，避免程序卡住时直接丢数据。",
    ),
    "sleep button action": (
        "按下睡眠按钮时执行的操作。",
        "笔记本键盘上的月亮键或 Fn 组合键可能触发该动作。",
        "一般设为睡眠；如果经常误触可设为“不采取操作”。",
    ),
    "lid open action": (
        "笔记本打开盖子时执行的操作。",
        "部分设备支持开盖自动唤醒或开机，具体可用选项取决于固件。",
        "不需要开盖自动唤醒时设为“不采取操作”。",
    ),
    "user interface sleep button action": (
        "开始菜单或界面中“睡眠”按钮对应的操作。",
        "决定点击界面睡眠按钮时系统进入睡眠还是其他状态。",
        "一般保持“睡眠”。",
    ),
    "device idle policy": (
        "设备的空闲电源策略。",
        "决定设备在空闲时是否积极进入低功耗状态，可能影响响应速度。",
        "有设备延迟或掉线问题时再排查，通常保持默认。",
    ),
    "link state power management": (
        "PCIe 链路状态电源管理（ASPM）。",
        "最大程度省电会降低空闲功耗，但可能增加显卡/NVMe 的延迟；关闭则链路保持活跃。",
        "台式机接通电源常用关闭；笔记本使用电池可选中等省电。",
    ),
    "gpu preference policy": (
        "GPU 的电源/性能偏好策略。",
        "用于在续航与性能之间选择倾向，具体选项取决于显卡驱动和 OEM。",
        "笔记本通常由显卡驱动和联想工具管理，保持一致即可。",
    ),
    "disconnected standby mode": (
        "断开连接待机模式。",
        "控制待机时是否保持网络连接；断开连接待机更省电，但后台同步可能暂停。",
        "如果待机时仍需要收邮件或远程连接，可检查此设置。",
    ),
    "dim display after": (
        "显示器在关闭前先变暗的空闲时间。",
        "这是关闭显示器前的中间步骤，设为 0 可禁用变暗。",
        "OLED 笔记本可适当缩短，减少高亮常亮时间。",
    ),
    "video power down timeout": (
        "显示器无操作后自动关闭的超时时间。",
        "时间越短越省电，但频繁熄灭可能打断阅读。",
        "使用电池时建议较短，接通电源按使用习惯设置。",
    ),
    "advanced color quality bias": (
        "高级颜色质量与功耗之间的倾向。",
        "更高的画质倾向可能增加显示功耗，节能倾向则更省电。",
        "对色彩有要求时保持较高画质；纯办公可默认。",
    ),
    "console lock display off timeout": (
        "锁定控制台后显示器保持点亮的超时时间。",
        "锁屏后若超过该时间仍无操作，显示器会关闭。",
        "希望锁屏后更快熄屏可缩短；需要锁屏显示时钟时保持较长。",
    ),
    "enable adaptive powerdown timeout.": (
        "是否启用自适应关闭显示器超时。",
        "系统根据用户活动和传感器信息动态决定何时关闭显示器。",
        "支持空闲检测的设备可启用；出现误熄屏时再关闭排查。",
    ),
    "allow display required policy": (
        "是否允许程序请求“显示必需”以保持屏幕点亮。",
        "播放视频或演示时，应用可以持有该请求阻止显示器关闭。",
        "如果希望看视频时不熄屏，保持启用。",
    ),
    "display brightness": (
        "笔记本内置屏幕的亮度百分比。",
        "可分别为接通电源和使用电池设置基准亮度，硬件亮度键仍然有效。",
        "与“显示器变暗亮度”保持合理差值，避免变暗后过暗。",
    ),
    "display dim brightness": (
        "显示器变暗时使用的亮度百分比。",
        "屏幕在关闭前会先降到这个亮度，较低更省电但可能看不清。",
        "建议不要设得太低，保证临时操作时仍能看清。",
    ),
    "enable adaptive brightness": (
        "是否启用自适应亮度。",
        "系统根据环境光传感器自动调整屏幕亮度，省电但有时亮度变化会显得突兀。",
        "对亮度变化敏感可关闭；希望自动省电可开启。",
    ),
    "standby reserve time": (
        "存在检测待机预留时间。",
        "与用户存在检测配合，在用户离开后保留一段待机缓冲时间。",
        "仅硬件支持存在检测时有意义，否则保持默认。",
    ),
    "non-sensor input presence timeout": (
        "无存在传感器时，根据输入判断用户离开的超时时间。",
        "在一段时间没有键鼠输入后，系统判断用户不在并调整待机策略。",
        "如果离开后电脑反应异常，可适当调大或禁用相关功能。",
    ),
    "standby budget grace period": (
        "待机预算的宽限期。",
        "在进入更严格的待机预算前，系统给后台任务留出的缓冲时间。",
        "通常保持默认。",
    ),
    "user presence prediction mode": (
        "用户存在预测模式。",
        "根据使用习惯和传感器数据预测用户是否即将离开或返回，提前调整电源状态。",
        "如果出现频繁误判，可关闭预测或改用固定超时。",
    ),
    "standby budget percent": (
        "待机预算百分比。",
        "控制给定时间内允许进入待机/低功耗状态的比例上限。",
        "属于存在感知待机的进阶参数，通常保持默认。",
    ),
    "standby reserve grace period": (
        "待机预留宽限期。",
        "用户离开后，系统在真正进入预留状态前保留的缓冲时间。",
        "通常保持默认。",
    ),
    "when sharing media": (
        "共享媒体文件时的电源行为。",
        "可设置共享媒体时阻止系统进入睡眠，或允许系统照常空闲。",
        "需要长时间对外共享文件时设为阻止空闲睡眠；否则保持允许。",
    ),
    "video playback quality bias": (
        "视频播放质量与功耗之间的倾向。",
        "偏向画质会使用更多硬件解码/显示资源，偏向省电则可能降低处理质量。",
        "电池下可偏向省电，接通电源可偏向画质。",
    ),
    "when playing video": (
        "播放视频时的电源计划倾向。",
        "可以选择优化视频质量、平衡或优化电池续航。",
        "看视频不想被打断时还可配合“共享媒体时”的防睡眠设置。",
    ),
    "display brightness weight": (
        "节能模式中屏幕亮度调整的权重。",
        "决定节能触发后降低屏幕亮度的幅度，权重越高越积极降低亮度。",
        "嫌节能后屏幕太暗可降低权重。",
    ),
    "energy saver policy": (
        "Windows 节能策略的开关与模式。",
        "启用后系统在电量较低或手动开启节能时降低亮度并限制后台活动。",
        "想延长续航可启用；接通电源高性能使用时不必强制开启。",
    ),
    "charge level": (
        "触发节能模式的电池电量阈值。",
        "当电池电量低于该百分比时，系统可自动进入节能状态。",
        "常用 20%–40%；经常携带出门可设高一些。",
    ),
    "critical battery notification": (
        "电量严重不足时是否显示通知。",
        "当电池达到严重低电量阈值时弹出提示，提醒接通电源。",
        "建议启用，避免突然休眠来不及保存。",
    ),
    "first low battery alarm action": (
        "电池电量较低时执行的操作。",
        "可以选择不采取操作、睡眠、休眠或关机等。",
        "一般只提示不操作，严重低电量时再自动休眠。",
    ),
    "low battery warning trip point": (
        "低电量警告的触发百分比。",
        "当电量降到该值时触发第一次低电量提示。",
        "建议设为 10%–20%，根据电池健康度调整。",
    ),
    "first power trip point": (
        "电池电源的第一个触发点。",
        "用于触发低电量级别的告警或动作，具体含义由电源策略解释。",
        "通常与低电量警告阈值配套设置，保持默认或与系统告警一致。",
    ),
    "low battery notification": (
        "电量较低时是否显示通知。",
        "电量低于低电量阈值时弹出系统通知。",
        "建议启用；若觉得打扰可关闭但保留严重低电量通知。",
    ),
    "second low battery alarm action": (
        "电池达到第二级低电量时的操作。",
        "通常在电量更低时执行睡眠、休眠或关机，避免电池过放。",
        "建议设为休眠或关机。",
    ),
    "reserve battery warning trip point": (
        "备用电池警告的触发百分比。",
        "当电池进入保留电量区间时触发第二次警告。",
        "一般设为 3%–7%，与“严重低电量操作”配合使用。",
    ),
    "networking connectivity in standby": (
        "待机状态下是否保持网络连接。",
        "启用后睡眠时仍可维持网络活动（取决于 Modern Standby 支持），会增加待机耗电。",
        "需要待机同步或远程唤醒时启用；想省电可设为断开连接。",
    ),
}

PROC_DETAIL_ZH = {
    "processor performance increase threshold": (
        "处理器性能提升的负载阈值。",
        "当利用率超过该阈值时提高性能状态；阈值越低越积极升频，越高越省电。",
        "游戏或卡顿可适当降低接通电源阈值；使用电池可保持默认。",
    ),
    "processor performance decrease threshold": (
        "处理器性能降低的负载阈值。",
        "当利用率低于该阈值时降低性能状态；阈值越低越晚降频，响应更好但更耗电。",
        "追求响应可降低使用电池阈值，追求续航可提高。",
    ),
    "processor performance core parking min cores": (
        "允许保持未停放（活跃）的最少核心百分比。",
        "下限越高，更多核心保持活跃，响应更好但空闲功耗更高。",
        "游戏本接通电源可设为 100% 减少卡顿；使用电池可降低。",
    ),
    "initial performance when unparked": (
        "核心解除停放时使用的初始性能状态。",
        "决定核心刚被唤醒时先以多高的性能运行，较高可减少启动延迟。",
        "对延迟敏感可提高；普通使用保持默认。",
    ),
    "processor performance core parking concurrency threshold": (
        "触发解除核心停放并发度的阈值。",
        "并发利用率达到阈值时，系统增加未停放核心数量。",
        "通常保持默认，过度调整可能造成核心频繁启停。",
    ),
    "processor performance core parking increase time": (
        "增加未停放核心前的观察时间。",
        "系统需要看到负载持续超过阈值一段时间才解除更多核心停放，时间越长越省电但响应越慢。",
        "卡顿明显时可缩短，续航优先可保持默认或加长。",
    ),
    "processor energy performance preference policy": (
        "处理器能量性能偏好（EPP）。",
        "数值越偏向性能，频率提升越积极；越偏向效率越省电，但可能限制睿频。",
        "接通电源可偏向性能，使用电池可偏向效率或保持平衡。",
    ),
    "allow throttle states": (
        "是否允许处理器使用节流状态（Throttle States）。",
        "启用后处理器可在空闲或轻载时通过节流降低功耗与温度。",
        "默认建议启用，除非排查异常降频。",
    ),
    "processor performance increase time": (
        "性能提升的采样/调整时间窗口。",
        "时间越短升频越积极但可能抖动，越长越平滑但响应变慢。",
        "通常保持默认；追求低延迟可小幅缩短。",
    ),
    "processor performance decrease policy": (
        "性能降低时采用单步、理想或其他下降策略。",
        "决定负载下降时频率回落的速度与方式。",
        "日常使用推荐默认的“理想”策略。",
    ),
    "processor performance core parking parked performance state": (
        "核心处于停放状态时使用的性能状态。",
        "停放核心保持低性能状态以省电，解除停放后再按策略升频。",
        "默认即可；出现唤醒卡顿时检查该值不要过低。",
    ),
    "processor performance boost policy": (
        "控制处理器是否允许进入性能加速（睿频）状态。",
        "较高百分比允许更积极地加速，数值限制会约束睿频上限。",
        "想要稳定温度可限制，追求性能保持默认或较高。",
    ),
    "processor performance increase policy": (
        "性能提升时采用单步、理想或其他上升策略。",
        "决定负载上升时升频的速度与平滑程度。",
        "一般保持默认“理想”策略。",
    ),
    "processor idle demote threshold": (
        "处理器空闲状态降级的利用率阈值。",
        "利用率低于该阈值时，核心会进入更深的空闲状态以省电。",
        "默认即可；出现音频爆音或延迟抖动时可适当调整。",
    ),
    "processor performance core parking distribution threshold": (
        "核心停放分布在大小核之间的阈值。",
        "决定负载在 P 核与 E 核之间如何分配以及哪些核心优先停放。",
        "只有大小核处理器且需要精细调优时才有意义，默认最稳。",
    ),
    "processor performance time check interval": (
        "处理器性能策略检查的间隔时间。",
        "间隔越短，频率调整越及时但开销略增；越长越平滑但响应变慢。",
        "通常保持默认。",
    ),
    "processor duty cycling": (
        "是否启用处理器占空比控制。",
        "让处理器在极轻负载下周期性地短暂休眠，进一步降低功耗。",
        "默认启用；遇到音频延迟或实时任务抖动时可尝试关闭。",
    ),
    "processor idle disable": (
        "是否禁用处理器空闲状态。",
        "启用“禁用”后处理器不会进入 C 状态，响应更快但空闲功耗和温度明显升高。",
        "只在排查特定延迟问题或极限性能测试时启用，日常务必保持禁用项关闭。",
    ),
    "latency sensitivity hint min unparked cores/packages": (
        "延迟敏感场景下保持未停放的最少核心/封装数。",
        "当系统判断负载对延迟敏感时，至少保留这么多核心处于活跃状态。",
        "游戏和实时音频可适当提高；普通办公保持默认。",
    ),
    "latency sensitivity hint processor performance": (
        "延迟敏感场景下的处理器性能提示。",
        "告诉系统在延迟敏感负载下应把性能提升到多高。",
        "一般保持默认，过高会增加功耗与发热。",
    ),
    "processor idle threshold scaling": (
        "是否根据性能状态缩放空闲阈值。",
        "启用后空闲状态的进入/退出阈值会随当前性能等级变化。",
        "通常保持启用。",
    ),
    "processor performance core parking decrease policy": (
        "减少未停放核心时采用的策略。",
        "决定负载下降后核心多快被重新停放，越积极越省电但可能增加下次唤醒延迟。",
        "普通使用保持默认。",
    ),
    "maximum processor frequency": (
        "限制处理器的最高运行频率（单位 MHz，0 表示不限制）。",
        "设置上限会直接限制性能峰值并降低发热噪音，但也可能造成明显卡顿。",
        "散热受限或想降噪时可限制；需要性能时务必设为 0 或较高值。",
    ),
    "processor idle promote threshold": (
        "处理器空闲状态提升的利用率阈值。",
        "利用率高于该阈值时，核心从深空闲状态提升到较浅状态以更快响应。",
        "默认即可；音频延迟问题可适当调整。",
    ),
    "processor performance history count": (
        "处理器性能策略使用的历史样本数量。",
        "样本越多频率调整越平滑但响应更慢，样本越少越敏感。",
        "一般保持默认。",
    ),
    "processor performance decrease time": (
        "性能降低的观察/采样时间。",
        "负载下降后需要持续多久才真正降频，时间越长性能保持越久。",
        "追求响应可加长，追求省电可缩短。",
    ),
    "heterogeneous policy in effect.": (
        "当前实际生效的异类（大小核）调度策略。",
        "由系统根据硬件和用户设置选择，通常只读或由固件决定。",
        "如果发现大小核调度异常，可检查“异类线程调度策略”而不是直接改这项。",
    ),
    "lower bound for processor performance throttling": (
        "处理器性能节流的下限。",
        "限制性能下降时最低不能低于该等级，避免为了省电降得过低。",
        "一般保持默认；希望响应更稳可适当提高。",
    ),
    "processor performance autonomous mode": (
        "是否让处理器自主决定性能状态（硬件自主模式，HWP）。",
        "启用后由 CPU 硬件快速调整频率，减少系统轮询延迟；关闭则更多依赖操作系统策略。",
        "现代 Intel/AMD 移动处理器建议启用。",
    ),
    "heterogeneous thread scheduling policy": (
        "大小核处理器上的线程调度策略。",
        "可优先使用性能核（P 核）、能效核（E 核）或自动选择；前者响应更好但更耗电，后者更省电。",
        "游戏/重负载可偏向性能核；续航优先可偏向能效核；普通使用选自动。",
    ),
    "processor performance core parking over utilization threshold": (
        "核心停放过度利用率阈值。",
        "当核心利用率超过该值时，系统会解除更多核心停放以避免过载。",
        "默认即可。",
    ),
    "system cooling policy": (
        "系统散热策略：主动或被动。",
        "主动会先提高风扇转速再降频，性能更稳但噪音更大；被动会先降频再加速风扇，更安静但可能更热。",
        "性能优先选主动；安静优先选被动，并注意温度。",
    ),
    "processor performance core parking soft park latency": (
        "核心软停泊的延迟阈值。",
        "核心进入浅度停泊后，在该延迟内唤醒可更快恢复。",
        "通常保持默认。",
    ),
    "processor idle state maximum": (
        "允许处理器进入的最深空闲状态（C 状态）。",
        "数值越高允许进入越深的省电状态；降低可减少唤醒延迟但增加功耗。",
        "一般保持默认；极端延迟敏感场景才需要限制。",
    ),
    "processor performance boost mode": (
        "处理器性能加速模式（睿频）。",
        "启用后 CPU 可在负载和散热允许时超过基础频率；禁用则锁定在基础频率附近，显著降温。",
        "游戏/渲染保持启用；想要低温低噪可尝试禁用，但性能会明显下降。",
    ),
    "processor idle time check": (
        "处理器空闲状态检查的时间间隔。",
        "决定系统多长时间评估一次是否进入/退出空闲状态。",
        "通常保持默认。",
    ),
    "processor performance core parking increase policy": (
        "增加未停放核心时采用的策略。",
        "决定负载上升时核心解除停放的积极程度。",
        "一般保持默认。",
    ),
    "processor autonomous activity window": (
        "处理器自主模式的活动窗口长度。",
        "硬件在该时间窗口内统计负载并决定频率，窗口越短响应越快但可能抖动。",
        "默认即可。",
    ),
    "processor performance core parking decrease time": (
        "减少未停放核心前的观察时间。",
        "负载下降后需要持续多久才重新停放核心，时间越短越省电。",
        "想省电可缩短；核心频繁启停导致卡顿时可加长。",
    ),
    "processor performance core parking utility distribution": (
        "核心停放利用率在核心间的分布方式。",
        "决定负载如何在未停放核心之间分摊，以及哪些核心优先被停放。",
        "通常保持默认。",
    ),
    "processor performance core parking max cores": (
        "允许保持未停放的最大核心百分比。",
        "上限越低越省电，但会限制多核性能；100% 表示最多可全部核心在线。",
        "性能优先保持 100%；续航优先可降低。",
    ),
    "processor performance core parking concurrency headroom threshold": (
        "核心停放的并发余量阈值。",
        "在并发利用率接近上限前提前解除核心停放，留出性能余量。",
        "默认即可。",
    ),
    "processor performance level increase threshold for processor power efficiency class 1 processor count increase": (
        "增加 E 核数量时触发性能等级提升的阈值。",
        "当 E 核负载达到该阈值时，系统提高 E 核的性能等级。",
        "通常保持默认。",
    ),
    "processor performance level decrease threshold for processor power efficiency class 1 processor count decrease": (
        "减少 E 核数量时触发性能等级降低的阈值。",
        "当 E 核负载低于该阈值时，系统降低 E 核性能等级或减少启用数量。",
        "通常保持默认。",
    ),
    "heterogeneous short running thread scheduling policy": (
        "短生命周期线程在大小核上的调度策略。",
        "决定短任务优先跑在 P 核还是 E 核，影响响应速度和能效。",
        "普通使用选自动；对延迟敏感可偏向 P 核。",
    ),
    "upper bound for processor performance throttling": (
        "处理器性能节流的上限。",
        "限制性能提升时最高不能超过该等级，可用于控制发热和功耗。",
        "想要稳定温度可降低；性能优先保持默认。",
    ),
    "initial performance for processor power efficiency class 1 when unparked": (
        "E 核解除停放时的初始性能等级。",
        "决定 E 核刚被启用时先以多高性能运行，避免唤醒后响应过慢。",
        "通常保持默认。",
    ),
    "a floor performance for processor power efficiency class 0 when there are processor power efficiency class 1 processors unparked": (
        "存在未停放 E 核时，P 核（能效等级 0）的最低性能下限。",
        "防止 P 核在 E 核活跃时被降得过低，保证关键线程仍有足够性能。",
        "对混合负载延迟敏感时可适当提高，一般保持默认。",
    ),
}


def _compose(title: str, en_name: str, sg_name: str, purpose: str, behavior: str, tips: str) -> str:
    intro = f"“{title}” · 分组“{sg_name}”。"
    if en_name and en_name.strip() and title != en_name:
        intro += f"\nWindows 名称：“{en_name}”。"
    parts = [intro]
    for head, text in (("用途", purpose), ("行为", behavior), ("实用建议", tips)):
        if text and text.strip():
            parts.append(f"{head}\n\n{text.strip()}")
    return "\n\n".join(parts)


def body_zh(en: str, guid: str, subgroup: str, title: str) -> str:
    raw = re.sub(r"^[-\d;,]+", "", en or "").strip()
    low = _norm(raw)
    sg_name = SUBGROUP_ZH.get(subgroup.lower(), "其他设置")

    if not raw or re.fullmatch(r"setting \([0-9a-f]{8}…\)", low):
        return _compose(
            title, "", sg_name,
            "OEM/驱动提供的扩展电源设置，当前导出中没有可读的友好名称。",
            f"GUID {guid} 由驱动或厂商固件定义，具体行为取决于对应硬件和驱动版本。",
            "没有厂商文档时建议保持默认；排查问题时只改动一项并记录原值。",
        )

    is_processor = subgroup.lower() == "54533251-82be-4824-96c1-47b60b740d00"
    if is_processor:
        base, e_core = _strip_e_suffix(low)
        special = {
            "initial performance for processor power efficiency class 1 when unparked": "initial performance for processor power efficiency class 1 when unparked",
            "a floor performance for processor power efficiency class 0 when there are processor power efficiency class 1 processors unparked": "a floor performance for processor power efficiency class 0 when there are processor power efficiency class 1 processors unparked",
        }
        detail_key = special.get(low, base)
        d = PROC_DETAIL_ZH.get(detail_key)
        if d:
            purpose, behavior, tips = d
            if e_core and not low.startswith("initial performance for processor power efficiency class 1"):
                behavior = behavior.rstrip() + " 此设置针对能效等级 1（E 核）；不带此后缀的同名设置通常针对 P 核。"
            return _compose(title, raw, sg_name, purpose, behavior, tips)

    d = DETAIL_ZH.get(low)
    if d:
        return _compose(title, raw, sg_name, *d)

    purpose, behavior, tips = _FALLBACK.get(sg_name, _FALLBACK["常规"])
    return _compose(title, raw, sg_name, purpose, behavior, tips)