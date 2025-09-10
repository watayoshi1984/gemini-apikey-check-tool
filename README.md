# Gemini API Key Checker

このツールは、Google Gemini APIのAPIキーが有効かどうかを確認するためのツールです。Google ColabおよびローカルのPython環境で使用できます。

## 機能

- 複数のGemini APIキーの有効性を一括でチェック
- 各APIキーの状態を詳細に表示（有効、無効、権限エラー、タイムアウトなど）
- Google ColabとローカルPython環境の両方に対応

## 使用方法

### Google Colabでの使用

1. `main.py`をGoogle Colabにアップロード
2. APIキーをコード内の`api_keys_to_test`リストに追加
3. スクリプトを実行

### ローカルPython環境での使用

1. 必要なパッケージをインストール:
   ```
   pip install -r requirements.txt
   ```
2. APIキーを`local.py`内の`api_keys_to_test`リストに追加
3. スクリプトを実行:
   ```
   python local.py
   ```

## ファイル構成

- `main.py`: Google Colab用のメインスクリプト
- `local.py`: ローカルPython環境用のスクリプト
- `requirements.txt`: ローカル環境で必要なパッケージリスト

## 注意事項

- APIキーはGemini APIへのアクセス権を持っている必要があります
- ネットワーク接続が必須です
- APIの利用制限に注意してください