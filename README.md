<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
  <img alt="JoeyD (@TengJoe) — Local-First Software, GNOME Desktop, AI Agent Tooling" src="./assets/hero-dark.svg" width="100%" />
</picture>

<br />

[![English](https://img.shields.io/badge/Language-English-0969DA?style=flat-square)](./README.md)
[![简体中文](https://img.shields.io/badge/语言-简体中文-1F2328?style=flat-square)](./README.zh-CN.md)
[![Followers](https://img.shields.io/github/followers/TengJoe?label=Followers&style=flat-square&color=3FB950)](https://github.com/TengJoe?tab=followers)
[![Projects](https://img.shields.io/badge/Original_%2F_Derived-4_projects-F0883E?style=flat-square)](./docs/REPOSITORIES.md)
[![Stack](https://img.shields.io/badge/Rust_%C2%B7_Python_%C2%B7_TypeScript-GNOME-58A6FF?style=flat-square)](#tech-stack)

**I build practical, local-first software — and make existing tools safer, calmer, and easier to live with.**

</div>

---

## Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/simple-weather-rs">SimpleWeather RS</a></h3>
      <p>
        <img src="https://img.shields.io/badge/v0.1.0-0969DA?style=flat-square" alt="v0.1.0" />
        <img src="https://img.shields.io/badge/Rust-DEA584?style=flat-square&logo=rust&logoColor=1f2328" alt="Rust" />
        <img src="https://img.shields.io/badge/GNOME_46--51-4A86CF?style=flat-square&logo=gnome&logoColor=white" alt="GNOME 46-51" />
        <img src="https://img.shields.io/badge/GPL--3.0-6E7781?style=flat-square" alt="GPL-3.0" />
      </p>
      <p>Zero-resident Rust weather backend (<code>weatherctl</code>) paired with a GNOME Shell 46–51 top-bar popover.</p>
      <ul>
        <li>Open-Meteo (default), NMC station calibration &amp; optional QWeather</li>
        <li>Hard local monthly quota circuit breaker &amp; official alert banner</li>
        <li><code>systemd</code> oneshot timer, bilingual UI &amp; Waybar JSON output</li>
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
      <p>Optical GNOME 51 icon normalization with a native Rust backend (Python fallback) and Libadwaita UI.</p>
      <ul>
        <li>83% convex-hull optical area balancing &amp; on-demand rounded backplates</li>
        <li>Per-icon SHA-256 rules, staleness alerts &amp; automatic theme following</li>
        <li>Isolated user theme, <code>flock</code> locking &amp; transactional rollback</li>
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
      <p>Bilingual native desktop DEB installer for Ubuntu and Debian — inspect first, install with confidence.</p>
      <ul>
        <li>APT preflight, post-authorization recheck &amp; pre-<code>dpkg</code> transaction guard</li>
        <li>Built-in light/dark/system theme, bilingual UI &amp; manual release check</li>
        <li>Per-user deployment with backup receipts &amp; hash-guarded rollback</li>
      </ul>
    </td>
    <td width="50%" valign="top">
      <h3><a href="https://github.com/TengJoe/openclaw-control-center-enhanced">OpenClaw Control Center Enhanced</a></h3>
      <p>
        <img src="https://img.shields.io/badge/Derived-8250DF?style=flat-square" alt="Derived" />
        <img src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" alt="TypeScript" />
        <img src="https://img.shields.io/badge/MIT-6E7781?style=flat-square" alt="MIT" />
        <img src="https://img.shields.io/github/stars/TengJoe/openclaw-control-center-enhanced?style=flat-square&color=F0883E" alt="Stars" />
      </p>
      <p>Security-first, local-first control center for OpenClaw runtime observability, usage, and task review.</p>
      <ul>
        <li>Read-only default boundary, localhost token wall &amp; fail-closed APIs</li>
        <li>Gzip, stale-while-revalidate caching, DEMO mode &amp; single-file bundle</li>
        <li>Light/dark themes &amp; cross-platform UI smoke checks</li>
      </ul>
    </td>
  </tr>
</table>

<sub><code>openclaw-control-center-enhanced</code> is derived from <a href="https://github.com/TianyiDataScience/openclaw-control-center">TianyiDataScience/openclaw-control-center</a>. Upstream authorship and licenses are preserved in each repository.</sub>

---

## Activity & Languages

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/stats-light.svg" />
    <img alt="GitHub Activity and Original Codebase Languages for TengJoe" src="./assets/stats-dark.svg" width="100%" />
  </picture>
</p>

<sub>Language share reflects non-fork source repositories only. Automatically refreshed daily via GitHub Actions.</sub>

---

## Focus Areas

| Area | What I build and explore |
| --- | --- |
| **Linux & GNOME Desktop** | Zero-resident utilities, optical polish, GTK 4 / Libadwaita / WebKitGTK interfaces, and safe per-user tooling |
| **AI Agent Tooling** | Local control centers, observability, usage boundaries, workflows, and fail-closed localhost security |
| **Local-First Engineering** | Keeping state, configuration, and caches on disk with inspectable plans and reversible changes |
| **Systems & CLI Automation** | Reliable tools in Rust, Python, TypeScript, and Shell that replace fragile manual steps |

## Tech Stack

<p>
  <strong>Languages</strong><br />
  <img src="https://img.shields.io/badge/Rust-161B22?style=flat-square&logo=rust&logoColor=DEA584" alt="Rust" />
  <img src="https://img.shields.io/badge/Python-161B22?style=flat-square&logo=python&logoColor=58A6FF" alt="Python" />
  <img src="https://img.shields.io/badge/TypeScript-161B22?style=flat-square&logo=typescript&logoColor=3178C6" alt="TypeScript" />
  <img src="https://img.shields.io/badge/JavaScript-161B22?style=flat-square&logo=javascript&logoColor=F7DF1E" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Shell-161B22?style=flat-square&logo=gnubash&logoColor=3FB950" alt="Shell" />
</p>

<p>
  <strong>Desktop &amp; UI</strong><br />
  <img src="https://img.shields.io/badge/GNOME_Shell-161B22?style=flat-square&logo=gnome&logoColor=FFFFFF" alt="GNOME Shell" />
  <img src="https://img.shields.io/badge/GTK_4-161B22?style=flat-square&logo=gtk&logoColor=58A6FF" alt="GTK 4" />
  <img src="https://img.shields.io/badge/Libadwaita-161B22?style=flat-square&logo=gnome&logoColor=81A1C1" alt="Libadwaita" />
  <img src="https://img.shields.io/badge/WebKitGTK-161B22?style=flat-square&logo=safari&logoColor=58A6FF" alt="WebKitGTK" />
</p>

<p>
  <strong>Ops &amp; Tooling</strong><br />
  <img src="https://img.shields.io/badge/Linux-161B22?style=flat-square&logo=linux&logoColor=FCC624" alt="Linux" />
  <img src="https://img.shields.io/badge/systemd-161B22?style=flat-square&logo=systemd&logoColor=3FB950" alt="systemd" />
  <img src="https://img.shields.io/badge/GitHub_Actions-161B22?style=flat-square&logo=githubactions&logoColor=58A6FF" alt="GitHub Actions" />
  <img src="https://img.shields.io/badge/OpenClaw-161B22?style=flat-square&logoColor=FFFFFF" alt="OpenClaw" />
</p>

---

## Explore

- **[Repository Index](docs/REPOSITORIES.md)** — All public repositories grouped by purpose, with Fork and derived-project attribution
- **[Star Collections](docs/STARS.md)** — Curated lists across AI Agents, Models, Automation, Apps, Network, Homelab, and Learning
- **[All Public Repositories](https://github.com/TengJoe?tab=repositories)** · **[GitHub Stars](https://github.com/TengJoe?tab=stars)**

**Browse by topic:**
[AI Agents](https://github.com/search?q=user%3ATengJoe%20topic%3Aai-agents%20fork%3Atrue&type=repositories) ·
[Models & APIs](https://github.com/search?q=user%3ATengJoe%20topic%3Aai-models%20fork%3Atrue&type=repositories) ·
[Automation](https://github.com/search?q=user%3ATengJoe%20topic%3Aautomation-tools%20fork%3Atrue&type=repositories) ·
[Desktop](https://github.com/search?q=user%3ATengJoe%20topic%3Adesktop-tools%20fork%3Atrue&type=repositories) ·
[Network](https://github.com/search?q=user%3ATengJoe%20topic%3Anetwork-tools%20fork%3Atrue&type=repositories) ·
[Homelab](https://github.com/search?q=user%3ATengJoe%20topic%3Ahomelab%20fork%3Atrue&type=repositories)

---

<div align="center">
  <sub>Forks and derived projects retain their original authorship and licensing. See each repository for details.</sub>
</div>
