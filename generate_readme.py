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

    mmwave_repos = []
    embedded_repos = []
    tool_repos = []
    misc_archived_repos = []

    ignored_names = {".github"}

    mmwave_metadata = {
        "mmwave_sdk_03_05_00_04": {
            "domain": "官方平台 SDK",
            "desc": "TI 官方 77GHz / 60GHz 毫米波雷達 SDK 03.05.00.04 平台套件（含 DPC / DPU 資料處理鏈）",
            "order": 1
        },
        "mmwave_automotive_toolbox_3_4_0": {
            "domain": "車載雷達應用",
            "desc": "TI 汽車車載毫米波雷達應用工具箱（車道偵測、車內乘員監測、防撞雷達 Demo）",
            "order": 2
        },
        "mmwave_industrial_toolbox_4_7_0": {
            "domain": "工業感測應用",
            "desc": "TI 工業毫米波雷達感測應用工具箱（人員計數、跌倒偵測、生命體徵監測、手勢識別）",
            "order": 3
        },
        "mmwave_matlab": {
            "domain": "點雲訊號處理",
            "desc": "TI 毫米波雷達點雲訊號處理、3D FFT 距離-都卜勒熱圖與即時視覺化分析（MATLAB）",
            "order": 4
        },
        "mmwave_workspace": {
            "domain": "整合工作區",
            "desc": "毫米波雷達整合工作空間、演算法原型測試與設定檔工具",
            "order": 5
        },
        "mmWave": {
            "domain": "感測模組範例",
            "desc": "基於 Batman Kit 毫米波雷達感測器模組之應用範例與驅動",
            "order": 6
        },
    }

    descriptions_override = {
        "heroku_line_bot": "Line Bot 雲端對話與遠端推播機器人",
        "test_tool": "早期測試輔助自動化腳本",
    }

    for r in repos:
        name = r.get("name", "")
        is_archived = r.get("isArchived", False)
        is_fork = r.get("isFork", False)
        url = r.get("url", f"https://github.com/topnav-dev/{name}")

        if name in ignored_names:
            continue

        item = {
            "name": name,
            "desc": r.get("description") or "",
            "url": url,
            "is_archived": is_archived,
            "is_fork": is_fork
        }

        name_lower = name.lower()
        if "mmwave" in name_lower:
            meta = mmwave_metadata.get(name, {
                "domain": "毫米波雷達",
                "desc": descriptions_override.get(name, item["desc"]),
                "order": 99
            })
            item["domain"] = meta["domain"]
            item["desc"] = meta["desc"]
            item["order"] = meta["order"]
            mmwave_repos.append(item)
        elif is_archived:
            item["desc"] = descriptions_override.get(name, item["desc"])
            misc_archived_repos.append(item)
        elif "gpm" in name_lower or "stm32" in name_lower or "snag" in name_lower or "toolchain" in name_lower:
            item["desc"] = descriptions_override.get(name, item["desc"])
            embedded_repos.append(item)
        else:
            item["desc"] = descriptions_override.get(name, item["desc"])
            tool_repos.append(item)

    mmwave_repos.sort(key=lambda x: x.get("order", 99))
    embedded_repos.sort(key=lambda x: x["name"])
    tool_repos.sort(key=lambda x: x["name"])
    misc_archived_repos.sort(key=lambda x: x["name"])

    lines = [
        "# topnav-dev",
        "",
        "歡迎來到 **TopNav Technology（拓航科技）** 開發組織。本組織專注於 **TI 毫米波雷達（mmWave Radar）感測應用**、**點雲訊號處理演算法**、**微控制器與物聯網通訊系統**。",
        ""
    ]

    # 1. TI 毫米波雷達專題（核心技術亮點）
    if mmwave_repos:
        lines.extend([
            "---",
            "",
            "## 📡 TI 毫米波雷達技術與演算法工具箱（TI mmWave Radar Solutions）",
            "",
            "| 模組 / 儲存庫 | 領域 / 分類 | 說明與用途 |",
            "| :--- | :--- | :--- |"
        ])
        for r in mmwave_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | **{r['domain']}** | {r['desc']} |")

    # 2. 嵌入式晶片與韌體平台（僅在有專案時渲染）
    if embedded_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 🚀 嵌入式韌體與晶片平台（Embedded Platforms & Firmware）",
            "",
            "| 專案 / 儲存庫 | 說明 |",
            "| :--- | :--- |"
        ])
        for r in embedded_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | {r['desc']} |")

    # 3. 桌面與除錯工具（僅在有專案時渲染）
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

    # 4. 其他歷史封存專案（僅在有非雷達的封存專案時渲染）
    if misc_archived_repos:
        lines.extend([
            "",
            "---",
            "",
            "## 📦 已封存歷史專案（Archived Projects）",
            "",
            "| 專案 / 儲存庫 | 說明 |",
            "| :--- | :--- |"
        ])
        for r in misc_archived_repos:
            lines.append(f"| [**{r['name']}**]({r['url']}) | 📦 **已歸檔** · {r['desc']} |")

    # 5. 自動化同步說明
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

    print("Generated refined README.md and profile/README.md for topnav-dev successfully.")

if __name__ == "__main__":
    main()
