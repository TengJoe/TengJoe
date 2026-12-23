<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="JoeyD (@TengJoe) — 本地优先软件、GNOME 桌面与 AI Agent 工具" src="./assets/hero-dark.svg" width="100%" />
</picture>

<br />

[![English](https://img.shields.io/badge/Language-English-1F2328?style=flat-square)](./README.md)
[![简体中文](https://img.shields.io/badge/语言-简体中文-0969DA?style=flat-square)](./README.zh-CN.md)
[![Followers](https://img.shields.io/github/followers/TengJoe?label=Followers&style=flat-square&color=3FB950)](https://github.com/TengJoe?tab=followers)
[![Projects](https://img.shields.io/badge/原创_%2F_衍生-4_个项目-F0883E?style=flat-square)](./docs/REPOSITORIES.md)
[![Stack](https://img.shields.io/badge/Rust_%C2%B7_Python_%C2%B7_TypeScript-GNOME-58A6FF?style=flat-square)](#技术栈)

**专注实用、克制、本地优先的软件 —— 也喜欢把现有工具打磨得更安全、更顺手。**

</div>

---

## 代表项目

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/simple-weather-rs">SimpleWeather RS（简约天气）</a></h3>
      <p>
        <img src="https://img.shields.io/badge/v0.1.0-0969DA?style=flat-square" alt="v0.1.0" />
        <img src="https://img.shields.io/badge/Rust-DEA584?style=flat-square&logo=rust&logoColor=1f2328" alt="Rust" />
        <img src="https://img.shields.io/badge/GNOME_46--51-4A86CF?style=flat-square&logo=gnome&logoColor=white" alt="GNOME 46-51" />
        <img src="https://img.shields.io/badge/GPL--3.0-6E7781?style=flat-square" alt="GPL-3.0" />
      </p>
      <p>零常驻 Rust 天气后端（<code>weatherctl</code>）+ GNOME Shell 46–51 顶栏弹出面板扩展。</p>
      <ul>
        <li>默认 Open-Meteo 免密钥，支持中央气象台地面站校准与可选和风天气</li>
        <li>本地按月配额硬熔断，官方气象预警横幅 + 五类自动预警通知</li>
        <li><code>systemd</code> oneshot 定时拉取，双语界面并支持 Waybar JSON 输出</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/icon-normalizer-plugin">Icon Normalizer</a></h3>
      <p>
        <img src="https://img.shields.io/badge/v1.3.11-0969DA?style=flat-square" alt="v1.3.11" />
        <img src="https://img.shields.io/badge/Rust-DEA584?style=flat-square&logo=rust&logoColor=1f2328" alt="Rust" />
        <img src="https://img.shields.io/badge/GJS_%2F_Libadwaita-4A86CF?style=flat-square&logo=gnome&logoColor=white" alt="GJS / Libadwaita" />
        <img src="https://img.shields.io/badge/GPL--3.0-6E7781?style=flat-square" alt="GPL-3.0" />
      </p>
      <p>GNOME 51 图标光学归一化工具，采用原生 Rust 后端（支持 Python 回退）与 Libadwaita 界面。</p>
      <ul>
        <li>83% 凸包光学面积平衡与按需圆角底板合成，输出 16–512 px 九档位图</li>
        <li>逐图标 SHA-256 指纹规则、换图失效告警与主题/强调色自动跟随</li>
        <li>独立用户主题隔离、<code>flock</code> 并发锁与事务级无损回滚</li>
      </ul>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/debloom">Debloom</a></h3>
      <p>
        <img src="https://img.shields.io/badge/v0.1.3-0969DA?style=flat-square" alt="v0.1.3" />
        <img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
        <img src="https://img.shields.io/badge/WebKitGTK_%2F_GTK4-4A86CF?style=flat-square&logo=gtk&logoColor=white" alt="WebKitGTK / GTK4" />
        <img src="https://img.shields.io/badge/Ubuntu_%2F_Debian-E95420?style=flat-square&logo=ubuntu&logoColor=white" alt="Ubuntu / Debian" />
      </p>
      <p>面向 Ubuntu / Debian 的双语原生 DEB 图形安装器 —— 先看清，再安装。</p>
      <ul>
        <li>APT 预检、系统授权后复查与 <code>dpkg</code> 执行前事务核对</li>
        <li>内置浅色/深色/跟随系统主题、中英文切换与手动检查更新</li>
        <li>普通用户级部署，附备份收据与哈希保护回退</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/openclaw-control-center-enhanced">OpenClaw Control Center Enhanced</a></h3>
      <p>
        <img src="https://img.shields.io/badge/衍生项目-8250DF?style=flat-square" alt="衍生项目" />
        <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
        <img src="https://img.shields.io/badge/MIT-6E7781?style=flat-square" alt="MIT" />
        <img src="https://img.shields.io/github/stars/TengJoe/openclaw-control-center-enhanced?style=flat-square&color=F0883E" alt="Stars" />
      </p>
      <p>安全优先、本地优先的 OpenClaw 控制中心，覆盖运行态观测、用量与任务审查。</p>
      <ul>
        <li>默认只读边界、localhost 本地令牌登录墙与缺省 fail-closed 接口保护</li>
        <li>Gzip 压缩、stale-while-revalidate 缓存、DEMO 预览模式与单文件打包</li>
        <li>明暗主题切换与跨平台 UI 冒烟测试</li>
      </ul>
    </td>
  </tr>
</table>

<sub><code>openclaw-control-center-enhanced</code> 基于 <a href="https://github.com/TianyiDataScience/openclaw-control-center">TianyiDataScience/openclaw-control-center</a> 演进。原作者署名与许可证均保留在各自仓库中。</sub>

---

## 活跃度与语言分布

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
    <img alt="TengJoe 的 GitHub 活跃度与原创仓库语言分布" src="./assets/stats-dark.svg" width="100%" />
  </picture>
</p>

<sub>语言占比仅统计非 Fork 的公开源仓库；由 GitHub Actions 每日自动刷新。</sub>

---

## 关注方向

| 方向 | 实践与关注内容 |
| --- | --- |
| **Linux 与 GNOME 桌面** | 零常驻小工具、视觉光学打磨、GTK 4 / Libadwaita / WebKitGTK 界面与安全的用户级工具 |
| **AI Agent 工具链** | 本地控制中心、运行观测、用量边界、工作流与 fail-closed 本地安全策略 |
| **本地优先工程** | 让状态、配置与缓存留在本机，提供可审查的执行计划与可逆变更 |
| **系统与 CLI 自动化** | 使用 Rust、Python、TypeScript 与 Shell 把脆弱的人工步骤做成可靠工具 |

## 技术栈

<p>
  <strong>编程语言</strong><br />
  <img src="https://img.shields.io/badge/Rust-161B22?style=flat-square&logo=rust&logoColor=DEA584" alt="Rust" />
  <img src="https://img.shields.io/badge/Python-161B22?style=flat-square&logo=python&logoColor=58A6FF" alt="Python" />
  <img src="https://img.shields.io/badge/TypeScript-161B22?style=flat-square&logo=typescript&logoColor=3178C6" alt="TypeScript" />
  <img src="https://img.shields.io/badge/JavaScript-161B22?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Shell-161B22?style=flat-square&logo=gnubash&logoColor=3FB950" alt="Shell" />
</p>

<p>
  <strong>桌面与界面</strong><br />
  <img src="https://img.shields.io/badge/GNOME_Shell-161B22?style=flat-square&logo=gnome&logoColor=FFFFFF" alt="GNOME Shell" />
  <img src="https://img.shields.io/badge/GTK_4-161B22?style=flat-square&logo=gtk&logoColor=58A6FF" alt="GTK 4" />
  <img src="https://img.shields.io/badge/Libadwaita-161B22?style=flat-square&logo=gnome&logoColor=81A1C1" alt="Libadwaita" />
  <img src="https://img.shields.io/badge/WebKitGTK-161B22?style=flat-square&logo=safari&logoColor=58A6FF" alt="WebKitGTK" />
</p>

<p>
  <strong>运维与工具链</strong><br />
  <img src="https://img.shields.io/badge/Linux-161B22?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux" />
  <img src="https://img.shields.io/badge/systemd-161B22?style=flat-square&logo=systemd&logoColor=3FB950" alt="systemd" />
  <img src="https://img.shields.io/badge/GitHub_Actions-161B22?style=flat-square&logo=githubactions&logoColor=58A6FF" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/OpenClaw-161B22?style=flat-square&logoColor=FFFFFF" alt="OpenClaw" />
</p>

---

## 浏览更多

- **[仓库索引](docs/REPOSITORIES.md)** — 按用途整理的公开仓库清单，记录 Fork / 衍生项目来源
- **[Star 收藏索引](docs/STARS.md)** — 涵盖 AI Agents、Models、Automation、Apps、Network、Homelab 与 Learning
- **[全部公开仓库](https://github.com/TengJoe?tab=repositories)** · **[GitHub Stars](https://github.com/TengJoe?tab=stars)**

**按主题筛选：**
[AI Agents](https://github.com/search?q=user%3ATengJoe%20topic%3Aai-agents%20fork%3Atrue&type=repositories) ·
[Models & APIs](https://github.com/search?q=user%3ATengJoe%20topic%3Aai-models%20fork%3Atrue&type=repositories) ·
[Automation](https://github.com/search?q=user%3ATengJoe%20topic%3Aautomation-tools%20fork%3Atrue&type=repositories) ·
[Desktop](https://github.com/search?q=user%3ATengJoe%20topic%3Adesktop-tools%20fork%3Atrue&type=repositories) ·
[Network](https://github.com/search?q=user%3ATengJoe%20topic%3Anetwork-tools%20fork%3Atrue&type=repositories) ·
[Homelab](https://github.com/search?q=user%3ATengJoe%20topic%3Ahomelab%20fork%3Atrue&type=repositories)

---

<div align="center">
  <sub>Fork 与衍生项目保留原作者署名和许可证信息，具体来源请查看对应仓库。</sub>
</div>
