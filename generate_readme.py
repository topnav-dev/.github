import json
import os
import sys

def main():
    json_path = sys.argv[1] if len(sys.argv) > 1 else "repos.json"
    if not os.path.exists(json_path):
        print(f"Error: {json_path} not found")
        sys.exit(1)

    with open(json_path, "r", encoding="utf-8") as f:
        repos = json.load(f)

    embedded_repos = []
    mmwave_repos = []
    tool_repos = []
    archived_repos = []

    ignored_names = {".github"}

    descriptions_override = {
        "GPM4_Platform_Code_V1.0.3_Release2": "GeneralPlus GPM4 晶片平台 SDK 與產品韌體架構（Release 2）",
        "GPM4_image_tool": "GPM4 影像、圖標與點陣字型二進位轉換工具",
        "stm32pio-f723": "STM32F723 晶片 PlatformIO 韌體專案與驅動架構",
        "snagboot": "嵌入式平台通用復原、開機導引與 Flash 燒錄工具",
        "toolchains-builder": "嵌入式 GCC 交叉編譯工具鏈建置與自動化腳本",
        "mmwave_sdk_03_05_00_04": "TI 毫米波雷達官方 SDK 03.05.00.04 平台套件",
        "mmwave_automotive_toolbox_3_4_0": "TI 汽車車載毫米波雷達應用工具箱（Automotive Toolbox）",
        "mmwave_industrial_toolbox_4_7_0": "TI 工業毫米波雷達感測應用工具箱（Industrial Toolbox）",
        "mmwave_matlab": "TI 毫米波雷達 Matlab 點雲訊號處理與即時視覺化分析",
        "mmwave_workspace": "毫米波雷達整合工作空間與演算法測試",
        "mmWave": "基於 Batman Kit 毫米波雷達感測器模組之應用範例",
        "electron-vue3-serial": "基於 Electron + Vue 3 開發之現代化跨平台序列埠除錯與通訊終端",
        "electron-vue3-serial-": "Electron + Vue 3 序列埠通訊專案分支",
        "jessibuca": "開源純 H5 跨平台低延遲直播流播放器前端組件",
        "heroku_line_bot": "Line Bot 雲端對話與遠端推播機器人",
        "test_tool": "早期測試輔助自動化腳本",
    }

    for r in repos:
        name = r.get("name", "")
        desc = descriptions_override.get(name, r.get("description") or "")
        is_archived = r.get("isArchived", False)
        is_fork = r.get("isFork", False)
        url = r.get("url", f"https://github.com/topnav-dev/{name}")

        if name in ignored_names:
            continue

        item = {
            "name": name,
            "desc": desc,
            "url": url,
            "is_archived": is_archived,
            "is_fork": is_fork
        }

        if is_archived:
            archived_repos.append(item)
            continue

        name_lower = name.lower()
        if "mmwave" in name_lower:
            mmwave_repos.append(item)
        elif "gpm" in name_lower or "stm32" in name_lower or "snag" in name_lower or "toolchain" in name_lower:
            embedded_repos.append(item)
        else:
            tool_repos.append(item)

    embedded_repos.sort(key=lambda x: x["name"])
    mmwave_repos.sort(key=lambda x: x["name"])
    tool_repos.sort(key=lambda x: x["name"])
    archived_repos.sort(key=lambda x: x["name"])

    lines = [
        "# topnav-dev",
        "",
        "歡迎來到 **TopNav Technology（拓航科技）** 開發組織。本組織專注於 **嵌入式系統開發**、**TI 毫米波雷達感測應用**、**微控制器平台 SDK 與編譯工具鏈** 以及 **跨平台桌面除錯工具**。",
        "",
        "---",
        "",
        "## 🚀 嵌入式韌體與晶片平台（Embedded Platforms & Firmware）",
        "",
        "| 專案 / 儲存庫 | 說明 |",
        "| :--- | :--- |"
    ]

    for r in embedded_repos:
        lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if mmwave_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 📡 毫米波雷達技術（TI mmWave Radar Solutions）",
            "",
            "| 專案 / 儲存庫 | 說明 |",
            "| :--- | :--- |"
        ])
        for r in mmwave_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if tool_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 💻 桌面端與除錯工具（Desktop & Development Tools）",
            "",
            "| 專案 / 儲存庫 | 說明 |",
            "| :--- | :--- |"
        ])
        for r in tool_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    if archived_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 📦 已封存專案（Archived Projects）",
            "",
            "| 專案 / 儲存庫 | 說明 |",
            "| :--- | :--- |"
        ])
        for r in archived_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | 📦 **已歸檔** · {r['desc']} |")

    lines.extend([
        "",
        "---",
        "",
        "## ⚙️ 組織首頁自動同步機制（GitHub Actions Automation）",
        "",
        "本首頁目錄由 **GitHub Actions** 搭配 `generate_readme.py` 定期巡檢並自動同步維護。"
    ])

    lines.append("")
    output_content = "\n".join(lines)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(output_content)

    os.makedirs("profile", exist_ok=True)
    with open("profile/README.md", "w", encoding="utf-8") as f:
        f.write(output_content)

    print("Generated README.md and profile/README.md for topnav-dev successfully.")

if __name__ == "__main__":
    main()
