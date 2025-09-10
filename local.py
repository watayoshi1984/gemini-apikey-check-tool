# 1. 必要なライブラリのインポート
import os
import google.generativeai as genai
from google.api_core import exceptions

# ↓↓↓ ここに確認したいAPIキーのリストを入力してください ↓↓↓
api_keys_to_test = [
    "ここにAPIキー",
    "ここにAPIキー",
]
# ↑↑↑ ここまで。必要に応じて、『"",』を増やして使用してください↑↑↑

def generate(api_key):
    """gemini公式仕様に基づくAPI通信テスト関数"""

    genai.configure(api_key=api_key)
    # 必要に応じて、最新モデルに更新してください。（例：gemini-2.5-flash）
    model = genai.GenerativeModel('gemini-2.5-pro')

    try:
        response = model.generate_content("こんにちは")
        return response is not None and len(response.text) > 0
    except Exception:
        return False

# --- メインのループ処理 ---
print("--- APIキーの有効性チェックを開始します ---")

for i, api_key in enumerate(api_keys_to_test):
    masked_key = f"{api_key[:4]}...{api_key[-4:]}"
    print(f"\n{i+1}番目のキーをチェック中: {masked_key}")

    try:
        if generate(api_key):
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

print("\n--- チェックが完了しました ---")