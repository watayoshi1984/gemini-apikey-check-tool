# 1. 必要なライブラリのインストール
!pip install -q google-generativeai

import os
from google import genai
from google.genai import types
from google.api_core import exceptions

# ↓↓↓ ここに確認したいAPIキーのリストを入力してください ↓↓↓
api_keys_to_test = [
    "ここにAPIキー",
    "ここにAPIキー",
]
# ↑↑↑ ここまで。必要に応じて、『"",』を増やして使用してください↑↑↑

def generate():
    """gemini公式仕様に基づくAPI通信テスト関数"""

    client = genai.Client(
        api_key=os.environ.get("GEMINI_API_KEY"),
    )
# 必要に応じて、最新モデルに更新してください。（例：gemini-2.5-flash）
    model = "gemini-2.5-pro"

    contents = [
        types.Content(
            role="user",
            parts=[
                types.Part.from_text(text="""こんにちは"""),
            ],
        ),
    ]

    generate_content_config = types.GenerateContent_config = types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(
            thinking_budget=-1,
        ),
    )

    response_received = False
    stream = client.models.generate_content_stream(
        model=model,
        contents=contents,
        config=generate_content_config,
    )

    for chunk in stream:
        response_received = True
        break

    return response_received

# --- メインのループ処理 ---
print("--- APIキーの有効性チェックを開始します ---")

for i, api_key in enumerate(api_keys_to_test):
    masked_key = f"{api_key[:4]}...{api_key[-4:]}"
    print(f"\n{i+1}番目のキーをチェック中: {masked_key}")

    try:
        os.environ["GEMINI_API_KEY"] = api_key

        if generate():
            print(f"  => 結果: ✅ 有効です。")
        else:
            print(f"  => 結果: ⚠️ 応答がありませんでした（コンテンツがブロックされた可能性があります）。")

    except exceptions.PermissionDenied:
        print(f"  => 結果: ⚠️ 権限エラーです。")
        print(f"     詳細: このキーではモデルへのアクセスが許可されていません。")
    except exceptions.InvalidArgument as e:
        if "API_KEY_INVALID" in str(e):
            print(f"  => 結果: ❌ 無効です (APIキーの形式が不正です)。")
        else:
            print(f"  => 結果: ⚠️ 引数エラーが発生しました。({e})")
    except exceptions.DeadlineExceeded:
        print(f"  => 結果: ⏳ タイムアウトしました。ネットワーク接続を確認してください。")
    except Exception as e:
        print(f"  => 結果: ⚠️ 不明なエラーが発生しました。")
        print(f"     詳細: {e}")
    finally:
        if "GEMINI_API_KEY" in os.environ:
            del os.environ["GEMINI_API_KEY"]

print("\n--- チェックが完了しました ---")