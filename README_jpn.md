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
  <b>日本語</b> |
  <a href="README_zho.md">简体中文</a> |
  <a href="README_por.md">Português</a>
</p>

### コンピューターで NEXUSWAVE を導入・更新

<p align="center">
  <img src="https://img.shields.io/badge/License-GPL--3.0--or--later-0284c7.svg" alt="License">
  <img src="https://img.shields.io/badge/Version-0.0.5-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-functional-94a3b8.svg" alt="Maturity">
</p>

---

**現状:** バージョン0.0.5。更新エンジン、コマンドライン、ウィンドウは自動テストでのみ試しています。リリース用の公開鍵は固定済みで、リリースチャネルはその鍵で署名されたリリースのみをインストールします。実際のインストールはまだ試していません。実機では何も試していません。

| | |
|---|---|
| テスト | 1217 (`pytest`) |

## 概要

NEXUSWAVEは、アナログFM放送を生成、処理、配信、監視、制御するためのノード、サブシステム、ツールからなるモジュール式プラットフォームです。MPXベースバンドを扱い、RFの生成や増幅は行いません。

NEXUSWAVE のリポジトリを、コマンドラインまたは 8 言語のウィンドウから 1 プロジェクトずつ検出・インストール・更新します。候補版は別フォルダーでビルドしてから配置します。リリース用の公開鍵は固定済みで、既定のチャネルはその鍵で署名されたリリースのみをインストールします。 ノード向けの署名付き更新パッケージの検証と、不良パッケージのロールバックのモデルもあります。まだどこからも使われておらず、機器やネットワークは読みません。

## スクリーンショット

<p align="center">
  <img src="docs/screenshots/updater-window.png" alt="テスト用マシンにファミリー全体を並べてクローンしたときのアップデーター画面。" width="100%">
</p>

<p align="center"><em>テスト用マシンにファミリー全体を並べてクローンしたときのアップデーター画面。</em></p>

<p align="center">
  <img src="docs/screenshots/updater-about.png" alt="アップデーターのバージョン情報ウィンドウ。" width="100%">
</p>

<p align="center"><em>アップデーターのバージョン情報ウィンドウ。</em></p>

## プロジェクトの状況

🟢 完了・検証済み · 🟡 既知の制限付きで動作 · 🟠 一部のみ、または未検証 · 🔴 未対応

| 項目 | 状態 | 意味 |
|---|---|---|
| ソフトウェア | 🟠 | 実装済み。自動テストでのみ確認。 |
| テスト | 🟠 | 一時リポジトリと模擬応答による確認。ファミリーのリリースは未インストール。 |
| ハードウェア | 🔴 | 実機では何も動かしていません。 |
| ドキュメント | 🟠 | 8言語のREADMEと初期メモ。コードとともに拡充します。 |

## できること

- 各リポジトリのマニフェストによる検出とバージョン比較
- 署名と SHA-256 の確認、段階的インストール、バックアップと巻き戻し
- 固定した鍵で検証するファミリーのリリース

## アーキテクチャ

<p align="center">
  <img src="images/architecture.svg" alt="NEXUSWAVE-UPDATER - アーキテクチャ" width="100%">
</p>

主な構成要素: Discovery, Verification, Staged install, Command line and window.

## リポジトリの構成

<p align="center">
  <img src="images/repository-structure.svg" alt="NEXUSWAVE-UPDATER - リポジトリの構成" width="100%">
</p>

## 使い始める

リポジトリをクローンし、検査とテストを実行します（Python 3.11以降。その他のツールはリポジトリの言語によります）。

```bash
git clone https://github.com/JuanenRac/NEXUSWAVE-UPDATER.git
cd NEXUSWAVE-UPDATER
python tools/nexuswave_ci_validate.py
python -m pip install -e ".[dev]"
python -m pytest tests -q
python -m nexuswave_updater --cli status
```

## 基本ルール

- ここにあるものは実機で検証していません。結果は文書、テスト、シミュレーターによるものです。
- 重要な保護は物理回路か独立した制御器が担い、どの権限やコマンドでも無効にできません。各ノードは自律性を保ちます。
- ベンチではダミーロードを使うかRF段を接続せず、国の法令を守ってください。

## 関連リポジトリ

**NEXUSWAVE** は独立したリポジトリで構成されています。それぞれに固有のバージョン、テスト、README があります。全体は次のとおりです。

* **[NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS)** - NEXUSWAVEのドキュメント、ブランド、README生成ツール
* **[NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE)** - NEXUSWAVEの共有コントラクト、モデル、スキーマ
* **[NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)** - NEXUSWAVEのバージョン管理されたHTTP、WebSocket、MQTTの契約
* **[NEXUSWAVE-SDK](https://github.com/JuanenRac/NEXUSWAVE-SDK)** - NEXUSWAVE APIのクライアントライブラリ
* **[NEXUSWAVE-TEST](https://github.com/JuanenRac/NEXUSWAVE-TEST)** - NEXUSWAVEのシミュレーター、適合ベクトル、試験ベンチ
* **[NEXUSWAVE-AUDIO-DSP](https://github.com/JuanenRac/NEXUSWAVE-AUDIO-DSP)** - 再利用可能なDSPアルゴリズムとMPX・RDSエンジン
* **[NEXUSWAVE-FIRMWARE](https://github.com/JuanenRac/NEXUSWAVE-FIRMWARE)** - NEXUSWAVEノード共通の組み込みソフトウェア
* **[NEXUSWAVE-NODE-IP-MPX](https://github.com/JuanenRac/NEXUSWAVE-NODE-IP-MPX)** - IP音声からステレオMPXとRDSへ
* **[NEXUSWAVE-NODE-RDS](https://github.com/JuanenRac/NEXUSWAVE-NODE-RDS)** - RDS生成ノード
* **[NEXUSWAVE-NODE-AUDIO-PROCESSOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-AUDIO-PROCESSOR)** - 音声処理と音源冗長化のノード
* **[NEXUSWAVE-NODE-MONITOR](https://github.com/JuanenRac/NEXUSWAVE-NODE-MONITOR)** - 音声・MPX・RDSのモニター兼アナライザー
* **[NEXUSWAVE-NODE-TRANSMITTER-CONTROL](https://github.com/JuanenRac/NEXUSWAVE-NODE-TRANSMITTER-CONTROL)** - 送信機のテレメトリ、アラーム、権限付き制御
* **[NEXUSWAVE-SERVER](https://github.com/JuanenRac/NEXUSWAVE-SERVER)** - NEXUSWAVEのAPIサーバー
* **[NEXUSWAVE-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-NETWORK)** - 転送、検出、安全な通信
* **[NEXUSWAVE-MONITORING](https://github.com/JuanenRac/NEXUSWAVE-MONITORING)** - サーバーのテレメトリ・アラームサービス
* **[NEXUSWAVE-UI](https://github.com/JuanenRac/NEXUSWAVE-UI)** - 共有Webコンポーネントとデザイン規則
* **[NEXUSWAVE-STUDIO](https://github.com/JuanenRac/NEXUSWAVE-STUDIO)** - NEXUSWAVEのWebコンソール
* **[NEXUSWAVE-HMI-LOCAL](https://github.com/JuanenRac/NEXUSWAVE-HMI-LOCAL)** - 操作用のローカルタッチスクリーン
* **[NEXUSWAVE-HMI-NETWORK](https://github.com/JuanenRac/NEXUSWAVE-HMI-NETWORK)** - 作業台や壁に置く独立型の操作パネルです。10.1 インチの ESP32-P4 タッチスクリーンが単独で動作し、Ethernet または Wi-Fi でサーバーに接続します。
* **[NEXUSWAVE-HARDWARE](https://github.com/JuanenRac/NEXUSWAVE-HARDWARE)** - 電子回路、機構、アナログMPX系
* **[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS)** - 試験・診断・保守のユーティリティ
* **NEXUSWAVE-UPDATER** (このリポジトリ) - コンピューターで NEXUSWAVE を導入・更新
* **[NEXUSWAVE-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-ANDROID)** - Androidでの遠隔操作と監視
* **[NEXUSWAVE-IOS](https://github.com/JuanenRac/NEXUSWAVE-IOS)** - iPhone での遠隔操作と監視
* **[NEXUSWAVE-WATCH-ANDROID](https://github.com/JuanenRac/NEXUSWAVE-WATCH-ANDROID)** - Wear OSウォッチでの状態とアラーム

## 👤 作者

**JuanenRac (Electro Hobby 3D)** · electrohobby3d@gmail.com

## ライセンス

GPL-3.0-or-later。[LICENSE](LICENSE)を参照。第三者のコードを再利用する前にライセンスを確認してください。
