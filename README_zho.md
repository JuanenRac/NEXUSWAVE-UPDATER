<!-- =============================================================================
NEXUSWAVE-UPDATER
Copyright (C) JuanenRac (Electro Hobby 3D) <electrohobby3d@gmail.com>
GPL-3.0-or-later - see LICENSE
============================================================================= -->

<p align="center">
  <img src="images/NEXUSWAVE_BANNER.svg" alt="NEXUSWAVE-UPDATER banner" width="100%">
</p>

# NEXUSWAVE-UPDATER

<p align="center">
  <a href="README.md">English</a> |
  <a href="README_spa.md">Español</a> |
  <a href="README_deu.md">Deutsch</a> |
  <a href="README_fra.md">Français</a> |
  <a href="README_ita.md">Italiano</a> |
  <a href="README_jpn.md">日本語</a> |
  <b>简体中文</b> |
  <a href="README_por.md">Português</a>
</p>

### 在计算机上安装和更新 NEXUSWAVE

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.5-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-94a3b8.svg" alt="Maturity">
</p>

---

**现状：** 0.0.5 版本。更新引擎、命令行和窗口仅通过自动化测试验证。发布公钥已固定：发布通道只安装用它签名的发布版本，且尚未试过任何实际安装。尚未在真实硬件上做任何试验。

| | |
|---|---|
| 测试 | 1217 (`pytest`) |

## 概述

NEXUSWAVE 是用于生成、处理、分发、监测和控制模拟调频广播的模块化平台，由节点、子系统和工具组成。它处理 MPX 基带信号，不产生也不放大射频。

可通过命令行或支持八种语言的窗口，逐个查找、安装和更新 NEXUSWAVE 仓库。每个候选版本先在单独的暂存文件夹中构建，然后才替换到位。发布公钥已固定，默认通道只安装用它签名的发布版本。 还包含节点签名更新包校验与故障包回滚的模型；目前尚无任何代码使用它，也不读取任何设备或网络。

## 界面截图

<p align="center">
  <img src="docs/screenshots/updater-window.png" alt="在测试机上将整个系列并排克隆后的更新器窗口。" width="100%">
</p>

<p align="center"><em>在测试机上将整个系列并排克隆后的更新器窗口。</em></p>

<p align="center">
  <img src="docs/screenshots/updater-about.png" alt="更新器的“关于”窗口。" width="100%">
</p>

<p align="center"><em>更新器的“关于”窗口。</em></p>

## 项目状态

🟢 已完成并验证 · 🟡 可用但有已知限制 · 🟠 部分完成或未验证 · 🔴 未完成

| 领域 | 状态 | 含义 |
|---|---|---|
| 软件 | 🟠 | 已编写，仅通过自动化测试。 |
| 测试 | 🟠 | 使用临时仓库和模拟应答；从未安装过本系列的发布版本。 |
| 硬件 | 🔴 | 尚未在真实硬件上运行。 |
| 文档 | 🟠 | 八种语言的 README 和初步说明，将随代码扩充。 |

## 功能

- 按各仓库的清单进行发现并比较版本
- 签名与 SHA-256 校验、分阶段安装、备份与回退
- 使用固定密钥校验本系列的发布版本

## 架构

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-UPDATER - 架构" width="100%">
</p>

主要组成部分: Discovery, Verification, Staged install, Command line and window.

## 仓库结构

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-UPDATER - 仓库结构" width="100%">
</p>

## 快速开始

克隆仓库后运行检查和测试（需要 Python 3.11 或更高版本；其他工具取决于仓库所用语言）：

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-UPDATER.git
cd NEXUSWAVE-UPDATER
python tools/nexuswave_ci_validate.py
python -m pip install -e ".[dev]"
python -m pytest tests -q
python -m nexuswave_updater --cli status
```

## 基本规则

- 本仓库内容未在真实硬件上验证；结果来自文档、测试或模拟器。
- 关键保护由物理电路或独立控制器实现，任何角色或命令都不能取代；每个节点保持本地自治。
- 台架试验请使用假负载或不接射频级，并遵守所在国家的法律。

## 相关仓库

**NEXUSWAVE** 由相互独立的仓库组成。每个仓库有自己的版本、测试和 README，完整列表如下：

* **[NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS)** - NEXUSWAVE 的文档、品牌与 README 生成器
* **[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE)** - NEXUSWAVE 的共享契约、模型与模式
* **[NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)** - NEXUSWAVE 带版本的 HTTP、WebSocket 与 MQTT 契约
* **[NEXUSWAVE-SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK)** - NEXUSWAVE API 的客户端库
* **[NEXUSWAVE-TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST)** - NEXUSWAVE 的模拟器、一致性向量与测试台
* **[NEXUSWAVE-AUDIO-DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP)** - 可复用的 DSP 算法与 MPX、RDS 引擎
* **[NEXUSWAVE-FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE)** - NEXUSWAVE 节点的通用嵌入式软件
* **[NEXUSWAVE-NODE-IP-MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX)** - IP 音频到立体声 MPX 与 RDS
* **[NEXUSWAVE-NODE-RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS)** - RDS 生成节点
* **[NEXUSWAVE-NODE-AUDIO-PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR)** - 音频处理与音源冗余节点
* **[NEXUSWAVE-NODE-MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR)** - 音频、MPX 与 RDS 监测分析节点
* **[NEXUSWAVE-NODE-TRANSMITTER-CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL)** - 发射机遥测、告警与授权控制
* **[NEXUSWAVE-SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER)** - NEXUSWAVE 的 API 服务器
* **[NEXUSWAVE-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK)** - 传输、发现与安全通信
* **[NEXUSWAVE-MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING)** - 服务器的遥测与告警服务
* **[NEXUSWAVE-UI](https://github.com/JuanenRac/NEXUSWAVE-UI)** - 共享网页组件与设计规则
* **[NEXUSWAVE-STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO)** - NEXUSWAVE 网页控制台
* **[NEXUSWAVE-HMI-LOCAL](https://github.com/JuanenRac/NEXUSWAVE-HMI-LOCAL)** - 本地操作触摸屏
* **[NEXUSWAVE-HMI-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK)** - 用于工作台或墙面的独立面板：10.1 英寸 ESP32-P4 触摸屏，可单独运行，通过以太网或 Wi-Fi 连接服务器。
* **[NEXUSWAVE-HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE)** - 电子、结构与模拟 MPX 链路
* **[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS)** - 测试、诊断与维护工具
* **NEXUSWAVE-UPDATER** (本仓库) - 在计算机上安装和更新 NEXUSWAVE
* **[NEXUSWAVE-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID)** - Android 远程操作与监控
* **[NEXUSWAVE-IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS)** - 在 iPhone 上远程操作和监控
* **[NEXUSWAVE-WATCH-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID)** - Wear OS 手表上的状态与告警

## 👤 作者

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## 许可证

GPL-3.0-or-later。见 [LICENSE](LICENSE)。复用第三方代码前请检查其许可证。
