# CLAUDE.md

Claude + GitHub での開発フローを練習するためのプロジェクト。

## プロジェクト構成

`src` レイアウト。パッケージ名は `hello_claude`（setuptools, `pyproject.toml` で管理）。

- `src/hello_claude/hello.py` — `HelloWorld` クラス（`greet(name)`）
- `src/hello_claude/main.py` — エントリーポイント。argparse でオプション解析、logging でログ出力
- `tests/test_hello.py` — パッケージをサブプロセス実行（`python -m hello_claude.main`）して標準出力を検証

## コマンド

- セットアップ: `pip install -e .`
- テスト: `python3 tests/test_hello.py`
- Lint: `ruff check .`
- フォーマットチェック: `ruff format --check .`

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

`.github/workflows/ci.yml` が `main` への push / PR で ruff の lint・フォーマットチェックと `test_hello.py` を実行する。
