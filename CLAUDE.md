# CLAUDE.md

Claude + GitHub での開発フローを練習するためのプロジェクト。

## 目的

名前を受け取り挨拶メッセージを返すだけの最小REST API（画面なし）。詳細spec は Notion の `開発アイテム` > `hello-claude` > `仕様` を参照。

## プロジェクト構成

`tests` のみフォルダ分割し、実行コードはリポジトリ直下に置く方針（`src` は作らない）。パッケージ化（setuptools 等での pip インストール可能化）もしない。依存パッケージ（FastAPI/uvicorn）は `requirements.txt` で管理。

- `hello.py` — `HelloWorld` クラス（`greet(name)` は文字列を返す）
- `app.py` — FastAPI アプリ本体（`GET /hello`, `GET /health`）
- `main.py` — エントリーポイント。argparse でオプション解析し、uvicorn でサーバーを起動
- `tests/test_hello.py` — 単体テスト。`HelloWorld` を直接 import して呼ぶ
- `tests/test_api.py` — システムテスト。FastAPI の `TestClient` で `/hello`・`/health` を検証

単体テストはロジックを、システムテストはAPIとしての配線（ルーティング・レスポンス形式）を検証する役割分担。

## コマンド

- セットアップ: `pip install -r requirements.txt`（開発時は `pip install -r requirements-dev.txt`）
- サーバー起動: `python3 main.py`
- テスト: `python3 tests/test_hello.py && python3 tests/test_api.py`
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

`.github/workflows/ci.yml` が `main` への push / PR で ruff の lint・フォーマットチェックと `tests/test_hello.py`・`tests/test_api.py` を実行する。

## Issue / PR テンプレート

- `.github/ISSUE_TEMPLATE/` に bug report / feature request テンプレートあり（blank issue は無効化済み）
- `.github/PULL_REQUEST_TEMPLATE.md` を PR 作成時に使う

## pre-commit

`.pre-commit-config.yaml` で、commit 時に ruff（lint・format）、push 時に単体テスト・システムテストを自動実行する。CI はこれと独立して同じチェックを行う最終防衛ライン。

## Dependabot

`.github/dependabot.yml` が GitHub Actions のバージョンを週次でチェックし、更新があれば PR を自動作成する。
