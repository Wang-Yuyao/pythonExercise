# PythonとOpenAI APIで画像説明ツールを作ってみた

## 概要（Overview）

本プロジェクトは、**Python と OpenAI API を利用して、画像の内容を自動で日本語説明文に変換するツール**です。

画像を入力するだけで、AI が以下のような情報を生成します。

- 画像のタイトル  
- 内容の詳細説明  
- 関連タグ  
- SNS や業務での活用案  

Lightning Talk（LT）や PoC、マルチモーダル AI の検証用途として作成しました。

---

## Features

- **画像 + テキストを同時に入力（マルチモーダル）**
-  **シンプルな Python 実装**
-  単一画像／複数画像（フォルダ）の分析に対応
- 視覚障害者向けの詳細な画像説明にも対応

---

## Tech Stack

- Python 3.10 以上  
- OpenAI Python SDK（公式）  
- OpenAI Responses API（画像対応モデル）

---

## インストール

### Python の確認

```bash
python --version
```
### 必要なライブラリのインストール
```bash
python -m pip install --upgrade openai pillow
```
### OpenAI API キーの設定
```bash
export OPENAI_API_KEY="your-api-key
```

## 使い方

### プログラムの起動

```bash
python main.py
```
