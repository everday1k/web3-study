# 📈 Crypto Price Tracker

Bitcoin (BTC) と Ethereum (ETH) のリアルタイム価格を **CoinGecko API** で取得し、
CSV に保存して **matplotlib** でグラフ化する Python スクリプトです。

![Price Chart](charts/price_history.png)

---

## 🚀 Features

| 機能 | 説明 |
|------|------|
| 価格取得 | CoinGecko 無料 API で BTC / ETH の USD 価格を取得 |
| CSV 保存 | `data/prices.csv` に timestamp 付きで追記保存 |
| グラフ生成 | デュアル軸チャートを `charts/price_history.png` に出力 |
| API キー不要 | CoinGecko の公開エンドポイントを使用 |

---

## 📁 Project Structure

```
crypto-price-tracker/
├── tracker.py          # メインスクリプト
├── requirements.txt    # 依存パッケージ
├── .gitignore
├── data/
│   └── prices.csv      # 取得履歴（自動生成）
└── charts/
    └── price_history.png  # グラフ画像（自動生成）
```

---

## ⚙️ Setup

### 1. リポジトリをクローン

```bash
git clone https://github.com/<your-username>/crypto-price-tracker.git
cd crypto-price-tracker
```

### 2. 依存パッケージをインストール

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

```bash
python3 tracker.py
```

実行すると以下が行われます：

1. CoinGecko API から BTC / ETH の現在価格を取得
2. `data/prices.csv` に追記（ファイルがなければ自動作成）
3. `charts/price_history.png` にグラフを保存

### 出力例

```
Fetching prices from CoinGecko …
  BTC: $84,521.00
  ETH: $3,124.56
Saved → /path/to/data/prices.csv
Chart saved → /path/to/charts/price_history.png
Done ✓
```

### cron で定期実行（例：1時間ごと）

```bash
0 * * * * /usr/bin/python3 /path/to/crypto-price-tracker/tracker.py
```

---

## 📊 CSV Format

`data/prices.csv` のフォーマット：

```csv
timestamp,bitcoin_usd,ethereum_usd
2025-04-16 08:50:00,84521.0,3124.56
2025-04-16 09:50:00,84700.0,3130.12
```

---

## 🛠️ Dependencies

- [requests](https://pypi.org/project/requests/) — HTTP クライアント
- [matplotlib](https://matplotlib.org/) — グラフ描画

---

## 📡 API

[CoinGecko Simple Price API](https://www.coingecko.com/en/api/documentation)

```
GET https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd
```

APIキー不要・無料枠あり（レート制限：30 calls/min）

---

## 📝 License

MIT