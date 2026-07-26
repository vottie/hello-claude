# CLAUDE.md

Claude + GitHub での開発フローを練習するためのプロジェクト。

## プロジェクト構成

`tests` のみフォルダ分割し、実行コードはリポジトリ直下に置く方針（`src` は作らない）。パッケージ化（setuptools 等での pip インストール可能化）もしない。

- `hello.py` — `HelloWorld` クラス（`greet(name)`）
- `main.py` — エントリーポイント。argparse でオプション解析、logging でログ出力
- `tests/test_hello.py` — `main.py` をサブプロセス実行して標準出力を検証

## コマンド

- テスト: `python3 tests/test_hello.py`
- Lint: `ruff check .`
- フォーマットチェック: `ruff format --check .`
- pre-commit セットアップ（初回のみ）: `pip install pre-commit && pre-commit install`（`.pre-commit-config.yaml` の `default_install_hook_types` により pre-commit/pre-push 両方のフックが入る）

## 開発フロー

1. `main` から `feature/xxx` ブランチを作成する
2. 変更をコミットし、`gh pr create` で PR を作成する
3. **マージはユーザーが行う。Claude は PR 作成までで、明示的な指示がない限りマージしない**
4. マージ後はユーザーからの報告を受けて `main` を pull し、ローカルの feature ブランチと古いリモート追跡参照を削除する

## ブランチ保護 (main)

- CI（`test` チェック）通過が必須
- 直接 push・強制 push・削除は禁止
- PR レビュー承認必須は無効（ソロ開発のため。GitHub は PR 作成者本人による承認を許可しないため有効にすると詰む）

## CI

`.github/workflows/ci.yml` が `main` への push / PR で ruff の lint・フォーマットチェックと `tests/test_hello.py` を実行する。

## Issue / PR テンプレート

- `.github/ISSUE_TEMPLATE/` に bug report / feature request テンプレートあり（blank issue は無効化済み）
- `.github/PULL_REQUEST_TEMPLATE.md` を PR 作成時に使う

## pre-commit

`.pre-commit-config.yaml` で、commit 時に ruff（lint・format）、push 時に `tests/test_hello.py` を自動実行する。CI はこれと独立して同じチェックを行う最終防衛ライン。

## Dependabot

`.github/dependabot.yml` が GitHub Actions のバージョンを週次でチェックし、更新があれば PR を自動作成する。
