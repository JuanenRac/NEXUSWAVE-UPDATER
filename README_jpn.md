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
  <img src="https://img.shields.io/badge/Version-0.0.1-1d4ed8.svg" alt="Version">
  <img src="https://img.shields.io/badge/Maturity-scaffolding-94a3b8.svg" alt="Maturity">
</p>

---

**現状:** バージョン0.0.1。更新エンジン、コマンドライン、ウィンドウは自動テストでのみ試しています。ファミリーのどのリポジトリにもリリースはなく、リリース鍵も未設定です。実機では何も試していません。

## 概要

NEXUSWAVEは、アナログFM放送を生成、処理、配信、監視、制御するためのノード、サブシステム、ツールからなるモジュール式プラットフォームです。MPXベースバンドを扱い、RFの生成や増幅は行いません。

NEXUSWAVE のリポジトリを、コマンドラインまたは 8 言語のウィンドウから 1 プロジェクトずつ検出・インストール・更新します。候補版は別フォルダーでビルドしてから配置します。どのリポジトリにもまだリリースがなく、リリース用の鍵も未設定のため、既定のチャネルは何もインストールしません。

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
- リリース鍵ができた後の、ファミリーのリリース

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

[NEXUSWAVE-TOOLS](https://github.com/JuanenRac/NEXUSWAVE-TOOLS) · [NEXUSWAVE-DOCS](https://github.com/JuanenRac/NEXUSWAVE-DOCS) · [NEXUSWAVE-CORE](https://github.com/JuanenRac/NEXUSWAVE-CORE) · [NEXUSWAVE-API](https://github.com/JuanenRac/NEXUSWAVE-API)

## ライセンス

GPL-3.0-or-later。[LICENSE](LICENSE)を参照。第三者のコードを再利用する前にライセンスを確認してください。
