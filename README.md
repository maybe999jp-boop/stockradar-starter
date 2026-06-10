# stockradar-starter

## ⚠️ 免責事項

**本ツールは投資助言ではありません。**
記載されている Gate 値・資金枠・スコア閾値はすべてサンプル値（例示）です。
実際の売買判断は全て自己責任で行ってください。

---

## 概要

日本株スイング投資向け Claude Code プラグインのスターターキットです。
以下の 3 機能を提供します:

| コマンド / スキル | 説明 |
|-----------------|------|
| `/kb-init` | KB（KnowledgeBase）雛形を現在のディレクトリに生成 |
| `/rule-log` | Gate判定・スコアを `KB/rule_fire_log.md` に記録（発動ログ） |
| `sanbou-protocol` | 投資判断前の認知バイアス自己診断（Claude が自動適用） |

また、Python ファイル保存時に構文チェックを行う PostToolUse フック（`py_compile_check.py`）が含まれます。

---

## セットアップ

### 1. リポジトリをクローン

```bash
git clone <this-repo> ~/my-stockradar
cd ~/my-stockradar
```

### 2. クローン先を指定して Claude Code を起動

```bash
claude --plugin-dir ~/my-stockradar
```

毎回フラグを付けたくない場合の恒久インストール方法は公式ドキュメント
https://code.claude.com/docs/en/plugins を参照してください。

### 3. KB 雛形を生成

Claude Code で以下を実行:

```
/kb-init
```

`KB/` ディレクトリ配下にテンプレートファイルが生成されます。

### 4. Gate 値を自分の値に変更

`KB/00_rules.md` を開き、`← 自分の値に変更` とコメントされている全行を編集してください。

### 5. py_compile フックの有効化（任意）

`.claude/settings.json` の `hooks` セクションにあるパスを確認し、
プロジェクトルートから `.claude/hooks/py_compile_check.py` が参照できることを確認してください。

---

## ディレクトリ構成

```
.claude-plugin/
  plugin.json          # プラグインマニフェスト
.claude/
  hooks/
    py_compile_check.py  # Pythonファイル保存時の構文チェック
  settings.json          # フック設定・権限設定
commands/
  kb-init.md           # /kb-init スラッシュコマンド
  rule-log.md          # /rule-log スラッシュコマンド
skills/
  sanbou-protocol/
    SKILL.md           # 認知バイアス自己診断スキル
KB/                    # /kb-init 実行後に生成される
  00_rules.md
  01_positions.md
  02_watchlist.md
  03_journal.md
  04_thesis.md
  rule_fire_log.md
```

---

## --plugin-dir でのテスト方法

別プロジェクトでこのプラグインをテストする場合:

```bash
mkdir /tmp/test-kb && cd /tmp/test-kb
claude --plugin-dir ~/my-stockradar
# Claude Code 起動後
/kb-init
```

`/tmp/test-kb/KB/` にテンプレートが生成されれば成功です。

---

## ライセンス

MIT
