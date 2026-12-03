import os
import requests
import fear_greed

def send_discord_notification(webhook_url, score, rating):
    # スコアによって絵文字を変える
    emoji = "😱" if score <= 25 else "😨" if score <= 45 else "😐" if score <= 55 else "😃" if score <= 75 else "🤑"

    content = (
        f"📊 **CNN Fear & Greed Index**\n"
        f"・スコア: **{score:.1f}** / 100 {emoji}\n"
        f"・状態: **{rating.upper()}**"
    )

    payload = {"content": content}
    response = requests.post(webhook_url, json=payload)
    response.raise_for_status()

def main():
    webhook_url = os.environ.get("DISCORD_WEBHOOK_URL")
    if not webhook_url:
        print("エラー: Webhook URLが設定されていません。")
        return

    # CNNからデータ取得
    data = fear_greed.get()
    score = data["score"]
    rating = data["rating"]

    send_discord_notification(webhook_url, score, rating)
    print(f"送信成功: {score} ({rating})")

if __name__ == "__main__":
    main()

