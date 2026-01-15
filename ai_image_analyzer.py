#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
🎨 AI画像説明

用途：
・画像の自動説明生成
・SNS投稿文作成
・ECサイト商品説明
・Lightning Talk / 社内デモ向け

必要：
pip install openai
"""

import os
import base64
from pathlib import Path
from openai import OpenAI


class ImageDescriptionGenerator:
    """AI画像説明生成クラス"""

    def __init__(self, api_key: str | None = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("環境変数 OPENAI_API_KEY が設定されていません")

        self.client = OpenAI(api_key=self.api_key)

    @staticmethod
    def encode_image(image_path: str) -> str:
        """画像をBase64にエンコード"""
        with open(image_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")

    def _call_vision_api(
        self,
        prompt: str,
        base64_image: str,
        max_tokens: int = 500,
    ) -> str:
        """Vision API 共通呼び出し"""
        # APIメソッドを使用
        response = self.client.chat.completions.create(
            model="gpt-4o",  # Vision対応の正しいモデル
            messages=[  
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": prompt},
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{base64_image}"
                            }
                        },
                    ],
                }
            ],
            max_tokens=max_tokens,
        )

        return response.choices[0].message.content

    # =========================
    # 基本機能
    # =========================

    def analyze_image(self, image_path: str) -> str:
        """画像の内容分析"""
        print(f"📸 画像を分析中：{image_path}")

        base64_image = self.encode_image(image_path)

        prompt = """
この画像を日本語で分析し、以下の形式で出力してください。

【タイトル】
一目で内容が分かる魅力的なタイトル

【説明】
画像の内容を具体的に説明してください。
（シーン、物体、色、雰囲気など）

【タグ】
関連する5〜8個のタグ（カンマ区切り）

【活用案】
SNS投稿やコンテンツ制作での活用方法
"""

        return self._call_vision_api(prompt, base64_image)

    def batch_analyze(self, folder_path: str) -> dict:
        """フォルダ内の画像を一括分析"""
        folder = Path(folder_path)
        extensions = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

        images = [f for f in folder.iterdir() if f.suffix.lower() in extensions]

        if not images:
            print("❌ フォルダ内に画像が見つかりません")
            return {}

        print(f"📁 {len(images)}枚の画像を検出しました")

        results = {}
        for idx, image in enumerate(images, 1):
            print("\n" + "=" * 60)
            print(f"[{idx}/{len(images)}] {image.name}")
            print("=" * 60)

            result = self.analyze_image(str(image))
            print(result)
            results[image.name] = result

        return results

    # =========================
    # 応用デモ
    # =========================

    def generate_sns_caption(self, image_path: str) -> str:
        """SNS投稿文生成"""
        base64_image = self.encode_image(image_path)

        prompt = """
これはSNS（Instagram / X）に投稿する写真です。
日本語で魅力的な投稿文を作成してください。

条件：
・2〜3文
・絵文字を3〜5個使用
・関連するハッシュタグを含める
"""

        return self._call_vision_api(prompt, base64_image, max_tokens=300)

    def generate_ec_description(self, image_path: str) -> str:
        """ECサイト商品説明生成"""
        base64_image = self.encode_image(image_path)

        prompt = """
これはECサイトで販売する商品の画像です。
約200文字の日本語で商品説明を書いてください。

含める内容：
・商品の特徴
・使用シーン
・購入するメリット
"""

        return self._call_vision_api(prompt, base64_image, max_tokens=300)

    def generate_accessibility_description(self, image_path: str) -> str:
        """視覚障害者向け画像説明"""
        base64_image = self.encode_image(image_path)

        prompt = """
この画像を視覚障害者の方にも理解できるよう、
日本語で丁寧に説明してください。

含める内容：
1. 画像全体の状況
2. 主な被写体と位置関係
3. 色や光の様子
4. 人物の動作や表情（いる場合）
5. 全体の雰囲気

客観的で分かりやすい表現を心がけてください。
"""

        return self._call_vision_api(prompt, base64_image, max_tokens=600)


# =========================
# デモ用関数
# =========================

def demo_single():
    print("\n🎯 単一画像分析デモ\n")
    gen = ImageDescriptionGenerator()

    path = input("画像ファイルのパスを入力してください: ").strip()
    if not os.path.exists(path):
        print("❌ ファイルが存在しません")
        return

    print("\n" + "=" * 60)
    print(gen.analyze_image(path))
    print("=" * 60)


def demo_batch():
    print("\n📁 複数画像一括分析デモ\n")
    gen = ImageDescriptionGenerator()

    folder = input("画像フォルダのパスを入力してください: ").strip()
    if not os.path.isdir(folder):
        print("❌ フォルダが存在しません")
        return

    gen.batch_analyze(folder)


def demo_sns_ec():
    print("\n📣 SNS / EC デモ\n")
    gen = ImageDescriptionGenerator()

    path = input("画像ファイルのパスを入力してください: ").strip()
    if not os.path.exists(path):
        print("❌ ファイルが存在しません")
        return

    print("\n" + "=" * 60)
    print("📸 SNS投稿文")
    print("=" * 60)
    print(gen.generate_sns_caption(path))

    print("\n" + "=" * 60)
    print("🛒 EC商品説明")
    print("=" * 60)
    print(gen.generate_ec_description(path))


def demo_accessibility():
    print("\n♿ アクセシビリティ支援デモ\n")
    gen = ImageDescriptionGenerator()

    path = input("画像ファイルのパスを入力してください: ").strip()
    if not os.path.exists(path):
        print("❌ ファイルが存在しません")
        return

    print("\n" + "=" * 60)
    print(gen.generate_accessibility_description(path))
    print("=" * 60)


def main():
    print("=" * 60)
    print("🎨 AI画像説明")
    print("=" * 60)
    print("1. 単一画像の分析")
    print("2. 複数画像の一括分析")
    print("3. SNS / EC 文案生成")
    print("4. アクセシビリティ支援") 

    choice = input("\n番号を選択してください (1-4): ").strip()

    try:
        if choice == "1":
            demo_single()
        elif choice == "2":
            demo_batch()
        elif choice == "3":
            demo_sns_ec()
        elif choice == "4":
            demo_accessibility()
        else:
            print("❌ 無効な選択です")
    except Exception as e:
        print(f"\n❌ エラーが発生しました: {e}")
        print("💡 OPENAI_API_KEY が正しく設定されているか確認してください")


if __name__ == "__main__":
    main()