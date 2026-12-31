#!/usr/bin/env python3
# 生成每个包的详情页：depictions/<包名>/depiction.json（Sileo 原生）和 index.html（Zebra 等用的网页版）。
# Sileo 不会按手机语言切换，所以默认英文，另加一个「中文」标签页；更新日志中英双语。
# 改详情页 / 加更新日志就改这个文件，然后运行：python3 depictions/make_depictions.py
import json, html, os

# 跳转页在 discord/index.html，换邀请链接只改那里
DISCORD = "https://oryanfang.github.io/repo/discord/"

BASE = "https://oryanfang.github.io/repo/depictions/"
HERE = os.path.dirname(os.path.abspath(__file__))

PACKAGES = {
"com.xyrith.xrkit": {
    "name": "xrkit", "tint": "#6FB596", "icon": True, "screenshots": [],
    "source": "https://github.com/oryanfang/xrkit",
    "en": {
        "intro": "All‑in‑one tweak for jailbroken iOS 17: Home Screen, Lock Screen, Control Center and the App Switcher, each change behind its own switch.",
        "note": "> **Only tested on iOS 17.3.1**; some features may not work on other versions. Requires a **roothide** jailbreak. The settings are in English and Chinese (About › Language).",
        "features": """**Home Screen**
- Hide the home bar, Today view, App Library, page dots, Search button, icon labels, notification badges
- Folders: hide the background, or show the folder as its first app's icon
- Layout: up to 6 columns and 8 rows per page; hide "+" and "Done" while editing; choose the page you land on after unlocking
- Dock: hide it, background style, icon count (3–6)
- Icon menu: Clear Badge, Copy Bundle ID, Force Quit, Relaunch
- Icons: badges in the app's own color, download percentage, fade when idle, haptic on tap
- Screenshots: skip the corner thumbnail
- Hide paste alerts: the "Pasted from…" banner and the "Pasting from…" spinner

**Lock Screen**
- Hide the flashlight / camera buttons, "Swipe up to open" and the Control Center hint
- Disable the camera swipe and pull‑down search
- Go straight to the Home Screen after Face ID
- Battery percentage while charging, Now Playing options

**Control Center**
- Background / module transparency, corner radius, hide the status bar, slider percentages
- Module loader (a CCSupport replacement): third‑party modules, and fixed modules can be moved and removed
- Built‑in modules: respring, lock, screenshot, auto‑brightness, clear apps, xrkit settings, VPN (long‑press to switch), dark mode, Night Shift, True Tone, keep awake, hotspot, location, network speed, battery info

**App Switcher**
- Layout: system / grid / iPad
- Hide titles and icons, long‑press to lock apps, pull down to clear all, memory usage on each card
- Card size, corners, spacing, position

Settings live in Settings › xrkit; some options need a respring.""",
        "rows": [("Version", "0.3.4"), ("Supported iOS", "iOS 17 (tested on 17.3.1)"), ("Jailbreak", "roothide"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues")],
    },
    "zh": {
        "intro": "iOS 17 越狱综合优化插件：主屏幕、锁屏、控制中心、多任务，一个插件里按需开关。",
        "note": "> **只在 iOS 17.3.1 上测试过**，其他版本可能部分功能不生效。需要 **roothide** 越狱环境。设置页有中文和英文（关于 › 语言）。",
        "features": """**主屏幕**
- 隐藏：底部横条、负一屏、App 资源库、页面圆点、底部搜索按钮、图标名称、通知角标
- 文件夹：隐藏背景、文件夹图标显示第一个 App 的图标
- 布局：每页最多 6 列、8 行；编辑时隐藏「+」和「完成」；解锁后进入的页面
- Dock：隐藏、背景样式、图标数量（3～6 个）
- 长按图标菜单：清除角标、复制 Bundle ID、强制退出、重新打开
- 图标：角标跟随 App 主色调、下载时显示百分比、静止时半透明、点按时震动
- 截图：不显示左下角预览
- 隐藏粘贴提示：「已从 xx 粘贴」横幅和「正在粘贴」转圈框

**锁屏**
- 隐藏手电筒 / 相机按钮、「上滑打开」、右上角控制中心提示条
- 禁止左滑打开相机、禁止下滑搜索
- 面容识别后直接进主屏幕
- 充电时显示电量、音乐播放器显示方式

**控制中心**
- 背景 / 模块透明度、模块圆角、隐藏状态栏、亮度和音量显示百分比
- 模块加载器（可替代 CCSupport）：加载第三方模块，原本固定的模块也能移动、删除
- 自带模块：注销、锁屏、截屏、自动亮度、清除后台、xrkit 设置、VPN（长按切换）、深色模式、夜览、原彩、常亮、个人热点、定位、实时网速、电池信息

**多任务**
- 排列样式：系统 / 网格 / iPad
- 隐藏卡片名称和图标、长按锁定 App、下拉清除全部、卡片上显示内存占用
- 卡片大小、圆角、间距、上下位置

设置在「设置 › xrkit」，部分选项需要注销才生效。""",
        "rows": [("版本", "0.3.4"), ("适用系统", "iOS 17（只在 17.3.1 测过）"), ("越狱环境", "roothide"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues")],
    },
    "changelog": [
        ("0.3.4", "- Keep Awake in Control Center now only works while unlocked: on the Lock Screen (for example when a notification lights it up) the screen dims and turns off as usual, and Keep Awake resumes after you unlock\n- New Report an Issue page in About: a problem report (versions, device model, changed settings, installed tweaks, recent crash logs; no device identifiers or file paths) you can read first, then save as an image with a QR code to send privately, copy, or open on GitHub. Replaces Copy Debug Info",
                  "- 控制中心「屏幕常亮」只在解锁时生效：在锁屏界面上（比如来通知时屏幕被点亮）会照常变暗熄屏，解锁后自动恢复常亮\n- 关于页新的「反馈问题」：整理一份问题报告（版本、机型、改过的设置、已装插件、最近的崩溃记录，不含设备标识和文件路径），先看全文，再存成带二维码的图片私信给作者、复制，或者去 GitHub 提。取代原来的「复制问题信息」"),
        ("0.3.3", "Added a Discord link for feedback and suggestions.", "新增 Discord 入口，可以反馈问题和提建议。"),
        ("0.3.2", "- Fixed: the Personal Hotspot control in Control Center lit up but didn't actually turn on the hotspot. It now works like the system's hotspot button and shows the real state\n- Fixed: with Pull Down to Clear on, swiping down from the top-right corner or the Dynamic Island inside an app could close the app. Card gestures now only work while the app switcher is open",
                  "- 修复：控制中心「个人热点」按钮亮了，热点却没有真正打开。现在和系统热点按钮走同一套开关，按钮显示实际状态\n- 修复：开着「下拉清除全部」时，在 App 里从右上角或灵动岛往下滑可能把 App 关掉。现在卡片手势只在多任务界面打开时生效"),
        ("0.3.1", "- Fixed: with Clear Badge on, long-pressing an app that has a badge crashed SpringBoard (could enter Safe Mode)\n- Fixed: Keep Awake in Control Center didn't stop the screen from dimming and auto-locking. It turns off again after a respring",
                  "- 修复：打开「清除角标」后，长按带角标的 App 会让 SpringBoard 崩溃（可能进入安全模式）\n- 修复：控制中心「屏幕常亮」打开后仍会变暗、自动锁屏；注销后会自动关闭"),
        ("0.3.0", "- Page after unlock: the last page you were on, or a fixed page (1–5)\n- New Icons page in the settings; Home Screen is shorter\n- Icon menu: Clear Badge\n- Hide Paste Alerts: no \"Pasted from…\" banner, and no \"Pasting from…\" spinner when pasting from another device\n- \"Update\" on the About page opens xrkit in Sileo\n- Donate on the About page",
                  "- 解锁后进入的页面：上次停留的页，或固定第 1～5 页\n- 设置新增「图标」页，主屏幕页更短了\n- 长按图标菜单：清除角标\n- 隐藏粘贴提示：不显示「已从 xx 粘贴」横幅，从其他设备粘贴时也不弹「正在粘贴」转圈框\n- 关于页「有新版」直接打开 Sileo 里的 xrkit\n- 关于页新增「捐赠」"),
        ("0.2.3", "- Fixed: after enabling More Controls, the new controls could be missing from Settings › Control Center because Settings kept running from before. The Respring button now also closes Settings\n- The More Controls description now says where to add them (Settings › Control Center › More Controls, tap +)",
                  "- 修复：打开「启用更多控件」后，「设置 › 控制中心」里可能看不到新控件（「设置」还是之前打开的那个）。现在「注销」按钮会顺便关掉「设置」\n- 「更多控件」的说明写清楚了添加位置（设置 › 控制中心 › 更多控制，点 ＋）"),
        ("0.2.2", "- New icon\n- Home Screen layout: up to 6 columns and 8 rows per page\n- Hide \"+\" and \"Done\" while editing the Home Screen\n- Icon menu: Copy Bundle ID, Force Quit, Relaunch\n- Haptic on tap\n- Memory usage on App Switcher cards",
                  "- 新图标\n- 主屏幕布局：每页最多 6 列、8 行\n- 编辑主屏幕时隐藏「+」和「完成」\n- 长按图标菜单：复制 Bundle ID、强制退出、重新打开\n- 点按图标时震动\n- 多任务卡片显示内存占用"),
        ("0.2.1", "- English settings, following the system language\n- About › Language: System / 中文 / English, no respring needed\n- \"Copy Debug Info\" is now always in English",
                  "- 设置页、弹窗和「需注销」标签有了英文，跟随系统语言\n- 关于页加「语言」：跟随系统 / 中文 / English，马上生效，不用注销\n- 「复制问题信息」统一用英文，方便贴进 GitHub Issue"),
        ("0.2.0", "First public release.", "第一个公开版本。"),
    ],
},
"com.xyrith.xrhea": {
    "name": "xrhea", "tint": "#14B8A6", "icon": True,
    "screenshots": [("en-battery", "Battery"), ("en-log", "Log"), ("en-alerts", "Alerts")],
    "screenshots_zh": [("zh-battery", "电池信息"), ("zh-log", "日志"), ("zh-alerts", "提示")],
    "source": "https://github.com/oryanfang/xrhea",
    "en": {
        "intro": "Battery and charging tweak for jailbroken iOS 17: detailed battery info, a real charge limit with scheduled full charge, heat protection, a battery log that shows where the charge goes, Low Power Mode automation, and short, readable alerts from the Dynamic Island.",
        "note": "> **Pre-release.** **Only tested on iOS 17.3.1**; some features may not work on other versions. Requires a **roothide** jailbreak. The settings are in English and Chinese (About › Language).",
        "features": """**Battery details**
- Maximum capacity, live power / voltage / current / temperature, time to full or to your limit
- While charging, power is what the charger delivers (matches a USB power meter)
- Charger info, capacity and cycle count
- ⚠️ on readings that need attention, with what to do about it

**Charge limit**
- Stop charging at 60–90%; the charger then powers the phone directly
- When you plug in: keep the limit, or charge to 100% this time
- Scheduled full charge: hold at the limit overnight, full by the time you set
- Monthly reminder to charge fully once

**Optimization**
- Heat protection while charging: stop charging or switch to intermittent charging at the set temperature (40 °C wired, 37 °C wireless recommended)
- Bypass while gaming: under heavy load, stop charging the battery and run on the charger to stay cooler
- Background drain alert: tells you when one app drains too much while locked

**Log**
- 24-hour battery level chart and 30 days of charging history, each with its own chart
- Measured speed for each charger, renamable
- Battery drain: standby drain, usage by app (all / while locked), push reconnects and network wakes
- Event log of key actions, plug-ins, screen locks, boot time and new crash logs, to track down restarts
- Export everything as one Markdown file to save or hand to an AI

**Low Power Mode**
- Turn it on below a set level, off once charged to a set level, on while locked, and on while charging
- Keep 120 Hz in Low Power Mode on ProMotion models; other power savings stay on

**Alerts**
- From the Dynamic Island (a long pill like the one iOS shows when you plug in, or a shorter one), or a banner on other phones
- Charging: plugged in, target level, limit reached, bypass started, fully charged, charging summary
- Issues: slow charging, slowed by heat, loose cable, plugged in but not charging, hot, charging in the cold
- Usage: standby drain, bedtime, high power draw, background drain, weekly summary
- Each alert has its own switch and a Preview button; quiet during Focus with your own exceptions; tap to open the related page

Settings live in Settings › xrhea.

**Known issue:** iPhone 15 Pro / 15 Pro Max sometimes restart with "AOP … low_latency(7) OUTBOX3 not ready". This is an Apple firmware problem that also happens without a jailbreak or tweaks; it is not caused by xrhea. Check About › Restart History; details in the README on GitHub.""",
        "rows": [("Version", "0.3.5 (pre-release)"), ("Supported iOS", "iOS 17 (tested on 17.3.1)"), ("Jailbreak", "roothide"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues"), ("Donate (WeChat)", "/blob/main/docs/wechat-reward.jpg")],
    },
    "zh": {
        "intro": "iOS 17 越狱电池与充电插件：详细的电池信息、真正能停充的充电上限和定时充满、高温保护、看得清电去哪了的电池日志、低电量模式自动开关，还有从灵动岛弹出的、一眼看得懂的提醒。",
        "note": "> **预览版。** **只在 iOS 17.3.1 上测试过**，其他版本可能部分功能不生效。需要 **roothide** 越狱环境。设置页有中文和英文（关于 › 语言）。",
        "features": """**电池信息**
- 最大容量，实时功率 / 电压 / 电流 / 温度，多久充满或充到上限
- 充电时的功率是充电头送进手机的功率（和 USB 数显线对得上）
- 充电器信息、容量和循环次数
- 需要注意的读数标 ⚠️，并给出处理办法

**充电上限**
- 充到 60%～90% 就停，之后电源直接给手机供电
- 插电时可以选「按上限停」或「这次充满」
- 定时充满：夜里先停在上限，在你设的时间前充满
- 每月提醒充满一次

**优化**
- 充电时的高温保护：达到设定温度（推荐有线 40℃、无线 37℃）就停充或改为间歇充电
- 边充边玩直充：负载高时停止给电池充电，由电源直接供电，温度更低
- 后台耗电提醒：某个 App 锁屏时耗电过多时提醒

**日志**
- 24 小时电量曲线、最近 30 天充电记录，每次都有曲线
- 每个充电器的实测速度，可以改名
- 耗电排查：锁屏待机速度、App 耗电排行（全部 / 锁屏时）、推送重连和网络唤醒次数
- 事件日志：关键动作、插拔、锁屏、开机时间和新的崩溃日志，方便排查重启
- 全部导出成一份 Markdown，可以保存或交给 AI 分析

**低电量模式**
- 低于设定电量自动开启、充到设定电量自动关闭、锁屏时开启、充电时开启
- ProMotion 机型在低电量模式下保持 120Hz，其他省电措施不变

**提醒**
- 从灵动岛弹出（和系统插电那条一样的长条，或者短条），没有灵动岛的机型用横幅
- 充电：插电、到点、到上限停充、开始直充、充满、拔线总结
- 异常：慢充、过热降速、接触不良、插着却不充、过热、低温充电
- 用电：锁屏掉电、睡前、高耗电、后台耗电、每周小结
- 每条单独开关，有「预览」；专注模式时静默，可以自选照常提醒的几条；点提醒打开相关页面

设置在「设置 › xrhea」。

**已知问题：** iPhone 15 Pro / 15 Pro Max 偶尔会因「AOP … low_latency(7) OUTBOX3 not ready」自动重启。这是苹果固件的问题，没越狱、没装插件的手机也会遇到，不是 xrhea 引起的。可以在「关于 › 重启记录」里确认原因，详见 GitHub 上的 README。""",
        "rows": [("版本", "0.3.5（预览版）"), ("适用系统", "iOS 17（只在 17.3.1 测过）"), ("越狱环境", "roothide"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues"), ("赞赏作者（微信）", "/blob/main/docs/wechat-reward.jpg")],
    },
    "changelog": [
        ("0.3.5 (pre-release)", "- Fixed: with \"Turn On While Charging\" on, Low Power Mode was turned off at 80%. It is now kept on until you unplug; \"Turn Off When Charged\" has no effect while it's on\n- Fixed: Low Power Mode could stay on after unplugging\n- Fixed: pulling down Notification Center could turn on Low Power Mode when \"Turn On When Locked\" was enabled\n- Fixed: Low Power Mode could stay on after a respring or restart\n- Added a Discord link for feedback and suggestions", "- 修复：开着「充电时开启」时，充到 80% 低电量模式会被关掉。现在会保持到拔线；开着它时「充电后关闭」不起作用\n- 修复：拔线后低电量模式有时一直开着\n- 修复：开着「锁屏时开启」时，下拉通知中心可能误开低电量模式\n- 修复：注销或重启后，低电量模式可能一直开着\n- 新增 Discord 入口，可以反馈问题和提建议"),
        ("0.3.4 (pre-release)", "New Charging Self-Test in About that tells you whether the plug-in alert works and why not; plug-in alert steps in the event log and recent records in Copy Debug Info; stuck alerts close after 20 seconds. Fixed Low Power Mode turning off on unlock while charging when both lock and charging rules are on.",
                                "关于页新增「插电自检」，直接告诉你插电提醒是否正常、没弹的原因；事件日志记下插电提醒的每一步，「复制问题信息」带上最近记录；卡住的提示 20 秒后自动收起。修复同时开着锁屏和充电两条规则时，插着电解锁会关掉低电量模式。"),
        ("0.3.3 (pre-release)", "New Restart History in About: boot times and system crash reasons only, with AOP coprocessor crashes labeled as a known Apple firmware issue. The README now documents the occasional AOP restarts on iPhone 15 Pro.",
                                "关于页新增「重启记录」：只有开机时间和系统崩溃原因，AOP 协处理器崩溃会标注为苹果固件的已知问题。README 标注了 iPhone 15 Pro 系列偶发的 AOP 重启问题。"),
        ("0.3.2 (pre-release)", "New event log (included in Log › Export): charging stopped / resumed, Low Power Mode switches, plug-ins, screen locks and boot time, plus the first line of any new system crash log, to help track down unexpected restarts. New Donate page in About.",
                                "新增事件日志（「日志 › 导出」里附带）：停充 / 恢复、低电量模式切换、插拔、锁屏和开机时间，以及新出现的系统崩溃日志第一行，用来排查意外重启。关于页新增「捐赠」。"),
        ("0.3.1 (pre-release)", "Fixed the weekly summary popping up again a few minutes after Monday 9:00, and Background Drain Alert repeating for the same app on the same day.",
                                "修复每周小结在周一 9:00 之后隔几分钟又弹一次，以及后台耗电提醒同一个 App 同一天重复弹。"),
        ("0.3.0 (pre-release)", "New Log: 24-hour battery chart, 30 days of charging history and measured charger speeds; Battery Drain: usage by app, standby drain and push reconnects; Markdown export; Bypass While Gaming and Background Drain Alert; separate wireless heat-protection temperature; Low Power Mode while charging; weekly summary and Bypass alerts; tap an alert to open the related page; Try It is now Preview.",
                                "新增日志：24 小时电量曲线、最近 30 天充电记录和充电器实测速度；耗电排查：App 耗电排行、锁屏待机速度和推送重连；Markdown 导出；边充边玩直充和后台耗电提醒；高温保护可单独设无线温度；充电时开启低电量模式；每周小结和直充提醒；点提醒打开相关页面；「试试看」改名「预览」。"),
        ("0.2.0 (pre-release)", "Scheduled full charge; heat protection (stop or intermittent charging); Low Power Mode automation and keeping 120 Hz in Low Power Mode; cleaner settings with sliders and new icons; the update check also finds pre-releases.",
                                "定时充满；高温保护（停充或间歇充电）；低电量模式自动开关，以及低电量模式下保持 120Hz；设置页精简排版，改用滑块和新图标；检查更新也能查到预览版。"),
        ("0.1.0 (pre-release)", "First release (pre-release): battery details, charge limit, Dynamic Island and banner alerts.",
                                "第一个版本（预览版）：电池信息、充电上限、灵动岛和横幅提醒。"),
    ],
},
"com.xyrith.xrsh": {
    "name": "xrsh", "tint": "#3B82F6", "icon": True,
    "screenshots": [("en-devices", "Devices"), ("terminal", "Terminal"), ("en-settings", "Settings")],
    "screenshots_zh": [("zh-devices", "设备页"), ("terminal", "终端"), ("zh-settings", "设置页")],
    "source": "https://github.com/oryanfang/xrsh-ios",
    "en": {
        "intro": "A lightweight SSH client and LAN scanner for iOS: scan your Wi‑Fi, tap a device, and you're in a terminal. On jailbroken devices the local terminal is a real shell.",
        "note": """- Only tested on a roothide‑jailbroken iPhone. The rootless package is the same app in a different location and hasn't been tested on a device
- If you installed xrsh with TrollStore before, uninstall it there first (it's the same app; both at once will conflict)
- Allow the Local Network permission on first launch, or no devices can be found
- License: PolyForm Noncommercial 1.0.0 (free for personal, noncommercial use)""",
        "features": """**Devices**
- Scans the current subnet for SSH devices, with device names and guessed types (Mac, Windows, Raspberry Pi, router…)
- Remembers the last scan; long‑press to name a device, copy its IP or connect
- Devices with passwordless login go straight to the terminal

**Terminal**
- SSH terminal with password or key login; host keys are remembered
- One‑tap passwordless login (ed25519; the private key stays in the Keychain)
- Local terminal: a real shell on jailbroken devices
- Command panel and SFTP file transfer

**AI assistant (optional, off by default)**
- Type `/xr` in a terminal to talk to an AI using your own OpenAI‑compatible API
- Read‑only commands run on their own, changes ask first, destructive commands are blocked

The UI is in English, Chinese, Japanese and Russian.""",
        "rows": [("Version", "1.1.1"), ("Supported iOS", "iOS 17 or later"), ("Jailbreak", "roothide (rootless untested)"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues")],
    },
    "zh": {
        "intro": "iOS 上轻量的 SSH 终端与局域网设备扫描工具：扫描 Wi‑Fi，点一下设备就进终端。越狱环境下本机终端是真 shell。",
        "note": """- 只在 roothide 越狱的 iPhone 上测过；rootless 版是同一个 App，装的位置不同，没有在真机上测过
- 如果之前用 TrollStore 装过 xrsh，请先在 TrollStore 里卸载，再从这里安装（两个是同一个 App，同时装会冲突）
- 首次打开要允许「本地网络」权限，否则扫描不到设备
- 许可：PolyForm Noncommercial 1.0.0（可以个人非商业使用）""",
        "features": """**设备页**
- 扫描当前 Wi‑Fi 网段，找出 SSH 设备，显示设备名和推测的类型（Mac、Windows、树莓派、路由器等）
- 记住上次扫描结果；长按设备可以起名、复制 IP、SSH 连接
- 设置过免密登录的设备点一下直接进终端

**终端页**
- SSH 终端，支持密码和密钥登录，记住主机密钥
- 一键设置免密登录（ed25519 密钥，私钥存在系统钥匙串）
- 本机终端：越狱环境下是真 shell
- 常用命令面板、SFTP 传文件

**AI 助手（可选，默认关闭）**
- 在终端输入 `/xr` 和 AI 对话，用你自己的 OpenAI 兼容接口
- 只读命令自动运行，会改动设备的命令先问你，危险命令直接禁止

界面有中文、英文、日语和俄语。""",
        "rows": [("版本", "1.1.1"), ("适用系统", "iOS 17 或更高"), ("越狱环境", "roothide（rootless 未测）"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues")],
    },
    "changelog": [
        ("1.1.1", "Added a Discord link for feedback and suggestions.", "新增 Discord 入口，可以反馈问题和提建议。"),
        ("1.1", "- AI assistant (optional, off by default): type `/xr` in a terminal\n- Japanese and Russian\n- Optional extras: tmux after SSH connects, device tools, saved connections\n- Fixes: Chinese input in the real shell, terminal text squeezed into two columns, Local Network prompt language",
                "- AI 助手（可选，默认关闭）：终端里输入 `/xr` 对话\n- 新增日语和俄语\n- 可选功能：SSH 连上后进入 tmux、设备小工具、常用连接\n- 修复：本机真 shell 中文输入、终端文字被挤成两列、「本地网络」权限提示的语言"),
        ("1.0", "First release.", "第一个版本。"),
    ],
},
"com.xyrith.xrsylph": {
    "name": "xrsylph", "tint": "#0EA5B7", "icon": True,
    "screenshots": [("en-drag", "Drag a Banner"), ("en-window", "Floating Window"), ("en-home", "Settings")],
    "screenshots_zh": [("zh-drag", "拖动横幅"), ("zh-window", "小窗"), ("zh-home", "设置首页")],
    "source": "https://github.com/oryanfang/xrsylph",
    "en": {
        "intro": "Reply in a floating window without leaving the app you're in: hold a notification banner, drag it to the side of the screen, and the app opens in a small window. Or hold the bottom of the screen to open one any time.",
        "note": "> **Preview release, portrait only for now.** Only tested on iOS 17.3.1 (iPhone 15 Pro Max); other versions and models may not work. Requires a **roothide** jailbreak. The settings are in English and Chinese (About › Language).",
        "features": """- Hold a notification banner from an allowed app, drag it to either side of the screen, and the app opens in a floating window
- Hold the bottom of the screen (or the clock) to open a window any time: release for the last app you used, slide to pick another
- Open in Window in the Home Screen icon menu, for every app
- Drag the window to move it; push it off the side to close; drag its side or bottom edge outward to go full screen
- Three keyboard styles, four window sizes; keep a fixed scale, or show more as the window gets bigger
- Quits the app about 10 seconds after you close the window, unless you open it again, or it is on a call, playing media or in Picture in Picture
- Launch Apps Early starts the app when a message arrives so the window opens faster (uses more battery, can be turned off)
- Turns itself off if SpringBoard quits unexpectedly three times in a row

**Known limits:** portrait only; system keyboard only; with Fits Size, some apps may not lay out correctly; whether it lands in the conversation is up to the app.

**Privacy:** nothing is collected or uploaded. The only network request is the About page checking GitHub for a new version. Issue reports are shown in full first and are never sent automatically.

Settings live in Settings › xrsylph.""",
        "rows": [("Version", "0.3.3 (pre-release)"), ("Supported iOS", "iOS 17 (tested on 17.3.1)"), ("Jailbreak", "roothide"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues")],
    },
    "zh": {
        "intro": "不离开当前应用，在悬浮窗里回消息：按住通知横幅，拖到屏幕侧边松手，那个应用就在小窗里打开。没有新消息时，按住屏幕底部也能打开。",
        "note": "> **预览版，目前只支持竖屏。** 只在 iOS 17.3.1（iPhone 15 Pro Max）上测试过，其他版本和机型可能不可用。需要 **roothide** 越狱环境。设置页有中文和英文（关于 › 语言）。",
        "features": """- 按住所选应用的通知横幅，拖到屏幕两侧松手，在小窗中打开这个应用
- 按住屏幕底部（或时间）随时打开小窗：松手打开上次用过的，滑动换一个
- 长按桌面图标，菜单里有「小窗打开」，所有应用可用
- 拖动小窗可以移动，推出侧边关闭，往外拖侧边或底边进入全屏
- 三种键盘样式，四档小窗大小；可以固定比例，也可以让小窗越大显示的内容越多
- 关闭小窗约 10 秒后自动结束应用；又打开了，或正在通话、播放、使用画中画时不结束
- 提前启动应用：来消息时先在后台启动，小窗打开更快（耗电量会增加，可以关闭）
- SpringBoard 连续三次异常退出时，插件自动停用

**已知限制：** 只支持竖屏；只支持系统键盘；选「随大小变化」时个别应用排版可能不正常；打开后停在聊天里还是首页，取决于应用自己。

**隐私：** 不收集、不上传任何内容。除了关于页到 GitHub 检查新版本，不联网。反馈报告会先完整显示，不会自动发送。

设置在「设置 › xrsylph」。""",
        "rows": [("版本", "0.3.3（预览版）"), ("适用系统", "iOS 17（只在 17.3.1 测过）"), ("越狱环境", "roothide"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues")],
    },
    "changelog": [
        ("0.3.3 (pre-release)", '- Report an Issue now puts together a report you can save as an image and send to the developer, with no GitHub account needed. You see the full text first, and nothing is sent automatically\n- An app is now quit whenever you do not open it again within 10 seconds of closing its window, even if it has a card in the app switcher. Apps on a call, playing media or in Picture in Picture are left alone\n- Fixed: in some apps, typing could push the content out of view\n- Fixed: an app using Picture in Picture could be quit after you closed its window',
                                '- 「反馈问题」会整理一份报告，可以存成图片直接发给作者，不需要 GitHub。内容会先完整显示，不会自动发送\n- 关闭小窗后，10 秒内没有再打开就结束应用，不再看多任务里有没有它的卡片。正在通话、播放或使用画中画时不会结束\n- 修复：在部分应用里打字时，内容会被顶出画面\n- 修复：使用画中画时，关闭小窗后应用可能被结束'),
        ("0.3.2 (pre-release)", '- Open a window any time, without waiting for a notification: hold the bottom of the screen until the app icons appear, then release to open the last app you used. Slide to pick another, or move away to cancel. You can switch to holding the clock at the top left under Gestures\n- Touch and hold a Home Screen icon and choose Open in Window. Works with every app\n- New Content option: Fixed Scale (the default) shrinks the full-screen app as a whole; Fits Size shows more as the window gets bigger\n- About 10 seconds after you push the window away or double-tap to close it, the app is quit. Apps with a card in the app switcher, on a call or playing media are left alone\n- The window now shows the whole app by default instead of cutting off the bottom, so it is taller than before\n- Going full screen from the window is smoother, with no pause or jump when you let go\n- Reorganized the Gestures page\n- Fixed: the latest messages could be hidden while typing\n- Fixed: taps near the bottom of the window could hit the keyboard instead\n- Fixed: with Launch Apps Early on, an app you had already opened could be closed by the tweak',
                                '- 不用等通知，随时打开小窗：按住屏幕底部，出现应用图标后松手，打开上次用过的；滑动换一个，移开取消。也可以在「手势」里改成按住左上角的时间\n- 长按桌面图标，菜单里多了「小窗打开」，所有应用都能用\n- 「显示内容」选项：「固定比例」（默认）把全屏的画面整个缩小；「随大小变化」是小窗越大，显示的内容越多\n- 推走或双击关闭小窗，约 10 秒后自动结束这个应用。多任务里有它的卡片，或正在通话、播放时，不会结束\n- 小窗默认显示应用的完整画面，不再裁掉底部，所以比之前高\n- 从小窗拉成全屏更连贯，松手后画面不再停顿或跳动\n- 重新整理了「手势」设置页\n- 修复：打字时，最新消息可能被挡住\n- 修复：点小窗底部时，可能误触到键盘\n- 修复：开着「提前启动应用」时，已经打开用过的应用可能被插件结束'),
        ("0.2.1 (pre-release)", "Added a Discord link for feedback and suggestions.", "新增 Discord 入口，可以反馈问题和提建议。"),
        ("0.2.0 (pre-release)", "First public release, portrait only.", "第一个公开版本，只支持竖屏。"),
    ],
},
"com.xyrith.xrlens": {
    "name": "xrlens", "tint": "#0EA5B7", "icon": True,
    "screenshots": [("en-home", "Home"), ("en-colors", "Colors"), ("en-night", "Night and Screen Off")],
    "screenshots_zh": [("zh-home", "首页"), ("zh-colors", "颜色"), ("zh-night", "夜间与熄屏")],
    "source": "https://github.com/oryanfang/xrlens",
    "en": {
        "intro": "A notification light inside the Dynamic Island for jailbroken iOS 17: a small light at the spot of the camera / microphone dot that slowly breathes in the app's color while you have unread notifications, and goes out once you've seen them.",
        "note": "> **Only tested on iOS 17.3.1 (iPhone 15 Pro Max)**; other versions and models may not work. Requires a **roothide** jailbreak. The settings are in English and Chinese (About › Language).",
        "features": """**The light**
- Sits inside the Dynamic Island at the spot of the system privacy dot, drawn the same way the system draws that dot
- Breathe, blink or steady, with adjustable speed, brightness and size
- Several apps with unread notifications take turns, one color each
- The home page shows what the light is doing and why, with buttons to mark all as read and to try it out

**Colors**
- By category: Messages, Social, Mail, Work, Shopping and Entertainment; apps are sorted by their App Store category, and categories can be added, renamed, recolored or deleted
- By app: the color is taken from each app's icon, and any of them can be changed
- Greens and oranges close to the camera / microphone indicators are blocked by default

**When to light**
- Only for the apps you choose, or for all of them; opening an app counts as reading
- Pause during Focus
- Charging, full and low battery lights, shown only when nothing is unread
- Steps aside while the camera or microphone is in use or the Dynamic Island shows a timer, music and the like; dims to half after 30 minutes unseen

**Night and screen off**
- Scheduled off hours
- Screen-off light (beta): with Always On Display off, keeps only the light visible after the screen turns off while something is unread; breathes for 8 seconds, 1 minute, 5 minutes or always; optionally stays steady afterwards and shows in Low Power Mode too

**Privacy:** xrlens only notes which app a notification came from, never its content. Nothing leaves the phone except the About page checking GitHub for a new version.

Settings live in Settings › xrlens.""",
        "rows": [("Version", "0.2.2"), ("Supported iOS", "iOS 17 (tested on 17.3.1)"), ("Jailbreak", "roothide"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues"), ("Donate (WeChat)", "/blob/main/docs/wechat-reward.jpg")],
    },
    "zh": {
        "intro": "iOS 17 越狱的灵动岛通知灯：灵动岛里、系统摄像头 / 麦克风指示点的位置有一颗小灯，有未读通知时按应用的颜色缓慢呼吸，看过就熄灭。",
        "note": "> **只在 iOS 17.3.1（iPhone 15 Pro Max）上测试过**，其他版本和机型可能不可用。需要 **roothide** 越狱环境。设置页有中文和英文（关于 › 语言）。",
        "features": """**灯**
- 位于灵动岛内系统隐私指示点的位置，显示方式和系统画那颗点相同
- 呼吸、闪烁、常亮三种模式，速度、亮度、大小可调
- 多个应用有未读时轮流显示，每个应用一种颜色
- 首页显示灯现在的状态和原因，可以一键全部标为已读，也可以测试一下

**颜色**
- 按分类：默认有信息、社交、邮件、工作、购物、娱乐六类，应用按 App Store 分类自动归类；分类可以添加、改名、改色、删除
- 按应用：颜色从应用图标识别，每个都可以改
- 和系统摄像头 / 麦克风指示灯相近的绿色、橙色默认不能选

**亮灯时机**
- 只对选中的应用亮灯，或对所有应用亮灯；打开应用即视为已读
- 专注模式下暂停
- 充电、充满、低电量提示，只在没有未读通知时显示
- 摄像头或麦克风使用中、灵动岛显示计时器、音乐等内容时暂时隐藏；超过 30 分钟未查看，亮度减半

**夜间与熄屏**
- 定时关闭
- 熄屏显示（测试版）：未开启「全天候显示」时，如有未读通知，屏幕关闭后只显示灵动岛里的灯；呼吸 8 秒、1 分、5 分或一直，可选呼吸结束后常亮、低电量模式下也显示

**隐私：** xrlens 只记录通知来自哪个应用，从不读取通知内容。除了关于页到 GitHub 检查新版本，不联网。

设置在「设置 › xrlens」。""",
        "rows": [("版本", "0.2.2"), ("适用系统", "iOS 17（只在 17.3.1 测过）"), ("越狱环境", "roothide"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues"), ("赞赏作者（微信）", "/blob/main/docs/wechat-reward.jpg")],
    },
    "changelog": [
        ("0.2.2", "Added a Discord link for feedback and suggestions.", "新增 Discord 入口，可以反馈问题和提建议。"),
        ("0.2.1", "New screen-off switches, both off by default: Show in Low Power Mode, and Stay On After Breathing (when off, the light turns off and the screen goes fully dark after breathing; turn it on to keep the steady light from 0.1.0). Fixed: breathing stopped after about 8 seconds with 1 Min / 5 Min / Always; no light in Low Power Mode with no explanation; the home bar, and the lock icon and gray outline in the Dynamic Island, still showing while the screen-off light was on.",
                  "熄屏显示新增两个开关，默认都关闭：「低电量模式下也显示」，以及「呼吸结束后常亮」（关闭时呼吸结束后提示灯熄灭、屏幕完全变黑；想保留 0.1.0 的常亮效果请打开）。修复：熄屏呼吸选「1 分」「5 分」「一直」时约 8 秒就停止；低电量模式下不亮也没有说明；熄屏显示时底部白条、灵动岛里的锁图标和灰色描边仍然可见。"),
        ("0.1.0", "First release.", "第一个版本。"),
    ],
},
"com.xyrith.xrxichuang": {
    "name": "西窗", "tint": "#C08A4E", "icon": True,
    "screenshots": [("en-day", "Day"), ("en-night", "Night")],
    "screenshots_zh": [("zh-day", "白天"), ("zh-night", "夜里")],
    "source": "https://github.com/oryanfang/xrxichuang",
    "en": {
        "intro": "Weather, sunlight and moonlight on your home screen. Icon shadows and a thin bright edge follow the sun and moon of a city you choose, and when it rains outside, it rains on your home screen.",
        "note": "> **Only tested on iOS 17.3.1 (iPhone 15 Pro Max)**; other versions and models may not work. Requires a **roothide** jailbreak. In Chinese and English.",
        "features": """**Light**
- The direction and length of shadows and bright edges are calculated from the real position of the sun and moon, and look different in clear, partly cloudy and overcast weather
- Adjust how dark the shadows are, hold the light at a fixed time, or add warm light around sunrise and sunset (off by default)
- The home screen dims after dark, by an amount you choose
- The 西窗 icon shows your wallpaper through it, like a folder, and its light changes too

**Weather**
- Rain, snow, fog and thunderstorms follow the real weather in your city. Light, moderate and heavy rain each look different
- Droplets stay after rain, dry slowly, and can be wiped away with a finger. You choose how long they last
- Every effect can be turned off, and so can following the weather

**Preview**
- See each kind of weather on a small home screen, and drag the timeline to watch the light from morning to night

**Photosensitivity:** thunderstorms include brief changes in brightness. You can turn this off in About.

**Battery:** moving weather such as rain, snow and fog uses noticeably more power. It only moves while you are looking at the home screen, and pauses in Low Power Mode by default.

**Privacy:** nothing is collected. Weather comes from Apple, which receives the coordinates of the chosen city. Location is used once, only when you tap Use My Current Location; the rounded coordinates are sent to Apple to look up the place name. GitHub is contacted only when you check for updates.""",
        "rows": [("Version", "1.2.3"), ("Supported iOS", "iOS 17 (tested on 17.3.1)"), ("Jailbreak", "roothide"), ("Author", "xyrith")],
        "buttons": [("Source Code", ""), ("Report an Issue", "/issues"), ("Donate (WeChat)", "/blob/main/docs/wechat-reward.jpg")],
    },
    "zh": {
        "intro": "让桌面有天气、日光和月光。图标的影子和一道细细的亮边，跟着你选的那座城市的太阳和月亮慢慢移动；外面下雨，桌面也下雨。",
        "note": "> **只在 iOS 17.3.1（iPhone 15 Pro Max）上测试过**，其他版本和机型可能不可用。需要 **roothide** 越狱环境。界面有中文和英文。",
        "features": """**光影**
- 影子和亮边的方向、长短由太阳和月亮的真实位置算出，晴天、多云、阴天各不相同
- 影子深浅可调；可以把光影固定在某个时刻；日出日落时可以加一片暖光（默认关闭）
- 天黑后自动调暗桌面，程度可调
- 西窗自己的图标像文件夹一样透出壁纸，光影跟着变化

**天气**
- 雨、雪、雾、雷雨跟随所选城市的真实天气。小雨、中雨、大雨各有各的样子
- 雨后留下水珠，会慢慢变干，也可以用手指擦掉。停留多久可以选
- 每一种都能单独关闭，也可以不跟随天气

**预览**
- 在一个小桌面上看各种天气，拖动时间轴看从早到晚的光

**光敏提示：** 雷雨天气包含短暂的亮度变化，光敏患者可在「关于」中关闭。

**耗电：** 雨、雪、雾这类会动的天气明显更耗电。只在看着桌面时才动，低电量模式下默认暂停。

**隐私：** 不收集任何信息。天气来自 Apple，请求时会发送所选城市的坐标；只有点「用我现在的位置」才定位一次，查地名时把取整后的坐标发给 Apple；只有检查更新时才访问 GitHub。""",
        "rows": [("版本", "1.2.3"), ("适用系统", "iOS 17（只在 17.3.1 测过）"), ("越狱环境", "roothide"), ("作者", "xyrith")],
        "buttons": [("源代码", ""), ("反馈问题", "/issues"), ("赞赏作者（微信）", "/blob/main/docs/wechat-reward.jpg")],
    },
    "changelog": [
        ("1.2.3", "Fixed: SpringBoard could crash into safe mode when opening an app or returning to the Home Screen. Water drops after rain now follow the page as you swipe, instead of showing the previous page for a moment. Fixed: some water drops did not match the color behind them.", "修复：打开 App 或返回桌面时，可能崩溃进入安全模式。雨后水珠里的图标会跟着翻页一起移动，不再先停在上一页。修复：部分雨后水珠的颜色和背景对不上。"),
        ("1.2.2", "Added a Discord link for feedback and suggestions.", "新增 Discord 入口，可以反馈问题和提建议。"),
        ("1.2.1", "Minor adjustments.", "细节调整。"),
        ("1.0.1", "New: the city page has Use My Current Location, so you no longer have to add a city in the Weather app first. It locates you once, only when you tap, saves coordinates rounded to about 1 km, and never runs in the background. Fixed: with no cities added in the Weather app, the city page wrongly said the list had an unknown format.", "新增：选城市页可以直接「用我现在的位置」，不用先去「天气」App 里添加城市。只有点了才定位一次，坐标取整到约一公里后保存，不会在后台定位。修复：「天气」App 里没有添加过城市时，误报「收藏格式认不出来」。"),
        ("1.0", "Winter Solstice. First public release, made on the day of the year with the longest shadows.", "冬至。第一个公开版本，定在一年里影子最长的这一天。"),
    ],
},
}


def stack(pkg, lang, shots):
    t = pkg[lang]
    views = [{"class": "DepictionMarkdownView", "markdown": t["intro"]}]
    if shots:
        views.append({"class": "DepictionScreenshotsView", "itemCornerRadius": 12, "itemSize": "{160, 347}",
                      "screenshots": [{"url": BASE + pid + "/" + n + ".png", "accessibilityText": a} for n, a in shots]})
    views += [{"class": "DepictionMarkdownView", "markdown": t["features"]},
              {"class": "DepictionSeparatorView"},
              {"class": "DepictionMarkdownView", "markdown": t["note"]},
              {"class": "DepictionSeparatorView"}]
    views += [{"class": "DepictionTableTextView", "title": k, "text": v} for k, v in t["rows"]]
    views += [{"class": "DepictionTableButtonView", "title": k, "action": pkg["source"] + suffix} for k, suffix in t["buttons"]]
    views += [{"class": "DepictionTableButtonView", "title": "Discord", "action": DISCORD}]
    return views


def md_html(text):
    out, inlist = [], False
    for line in text.split("\n"):
        line_html = html.escape(line.lstrip("> ")).replace("`", "")
        while "**" in line_html:
            line_html = line_html.replace("**", "<b>", 1).replace("**", "</b>", 1)
        if line.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append("<li>" + line_html[2:] + "</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if line.startswith("**") and line.endswith("**"): out.append("<h3>" + html.escape(line.strip("*")) + "</h3>")
        elif line.strip(): out.append("<p>" + line_html + "</p>")
    if inlist: out.append("</ul>")
    return "\n".join(out)


for pid, pkg in PACKAGES.items():
    d = os.path.join(HERE, pid)
    changelog = []
    for ver, en, zh in pkg["changelog"]:
        changelog += [{"class": "DepictionSubheaderView", "title": ver, "useBoldText": True},
                      {"class": "DepictionMarkdownView", "markdown": en + "\n\n" + zh}]
    depiction = {"minVersion": "0.1", "class": "DepictionTabView", "tintColor": pkg["tint"], "tabs": [
        {"tabname": "Details", "class": "DepictionStackView", "views": stack(pkg, "en", pkg["screenshots"])},
        {"tabname": "中文", "class": "DepictionStackView", "views": stack(pkg, "zh", pkg.get("screenshots_zh", pkg["screenshots"]))},
        {"tabname": "Changelog", "class": "DepictionStackView", "views": changelog},
    ]}
    with open(os.path.join(d, "depiction.json"), "w") as f:
        json.dump(depiction, f, ensure_ascii=False, indent=1)

    shots_html = "".join(f'<img src="{n}.png" alt="{html.escape(a)}">' for n, a in pkg["screenshots"])
    log_html = "".join(f"<h3>{ver}</h3>{md_html(en)}{md_html(zh)}" for ver, en, zh in pkg["changelog"])
    links = f'<a href="{pkg["source"]}">Source Code · 源代码</a> · <a href="{pkg["source"]}/issues">Report an Issue · 反馈问题</a> · <a href="{DISCORD}">Discord</a>'
    page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{pkg["name"]}</title><style>
body{{font:16px -apple-system,sans-serif;margin:0;padding:16px;background:#f2f2f7;color:#111}}
@media(prefers-color-scheme:dark){{body{{background:#000;color:#eee}}.card{{background:#1c1c1e!important}}}}
.card{{background:#fff;border-radius:12px;padding:12px 16px;margin-bottom:12px}}h3{{margin:12px 0 4px}}ul{{padding-left:20px;margin:4px 0}}
.head{{display:flex;align-items:center;gap:12px}}.head img{{width:60px;height:60px;border-radius:13px}}a{{color:{pkg["tint"]}}}
.shots{{display:flex;gap:8px;overflow-x:auto}}.shots img{{width:30%;min-width:120px;border-radius:10px}}</style></head><body>
<div class="card head"><img src="icon.png" alt=""><div><b>{pkg["name"]}</b> {pkg["en"]["rows"][0][1]}<br><small>{html.escape(pkg["en"]["intro"].split(":")[0])}</small></div></div>
{f'<div class="card shots">{shots_html}</div>' if shots_html else ""}
<div class="card">{md_html(pkg["en"]["intro"])}{md_html(pkg["en"]["features"])}</div>
<div class="card">{md_html(pkg["en"]["note"])}</div>
<div class="card"><h3>中文</h3>{md_html(pkg["zh"]["intro"])}{md_html(pkg["zh"]["features"])}{md_html(pkg["zh"]["note"])}</div>
<div class="card"><h3>Changelog · 更新日志</h3>{log_html}</div>
<div class="card">{links}</div>
</body></html>'''
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(page)
    print("写好", pid)
