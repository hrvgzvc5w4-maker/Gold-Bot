import requests, time
TOKEN = "9087036286:AAGGUTiM47ln_xRzmV0U8LTNucdLZkAeNCQ"
CHAT_ID = "5412025070"

def send(msg):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

send("البوت اشتغل ✅")

while True:
    try:
        r = requests.get("https://data-asg.goldprice.org/dbXRates/USD", timeout=15).json()
        price = r["items"][0]["curr"]
        send(f"سعر أونصة الذهب: {price} دولار")
    except Exception as e:
        send(f"في مشكلة: {e}")
    time.sleep(3600)
