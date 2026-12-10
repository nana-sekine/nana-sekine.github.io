import urllib.request
import json
from datetime import datetime, timedelta, timezone

# 福島県須賀川市の緯度・経度
LAT = 37.2872
LON = 140.3725

# Open-Meteo API（登録不要・無料）から1時間ごとの天気と気温を取得
url = (
    f"https://open-meteo.com?"
    f"latitude={LAT}&longitude={LON}&"
    f"hourly=weather_code,temperature_2m&"
    f"timezone=Asia%2FTokyo&forecast_days=2"
)

req = urllib.request.urlopen(url)
data = json.loads(req.read().decode("utf-8"))

# 日本時間の現在時刻を取得し、3時間後の「YYYY-MM-DDTHH:00」形式の文字列を作る
JST = timezone(timedelta(hours=9))
target_time = datetime.now(JST) + timedelta(hours=3)
target_str = target_time.strftime("%Y-%m-%dT%H:00")

# 予報データの中から3時間後のデータを探す
times = data["hourly"]["time"]
codes = data["hourly"]["weather_code"]
temps = data["hourly"]["temperature_2m"]

index = times.index(target_str)
w_code = codes[index]
temp = round(temps[index]) # 気温を四捨五入して整数にする

# 天気コード（WMOコード）をシンプルな日本語に変換
def code_to_japanese(code):
    if code in:
        return "晴れ"
    elif code in:
        return "くもり"
    elif code in:
        return "霧"
    elif code in:
        return "雨"
    elif code in:
        return "雪"
    elif code in:
        return "雷雨"
    else:
        return "不明"

weather_text = code_to_japanese(w_code)

# 「これから 晴れ 12℃」の形式で Weather.txt に書き出し
output = f"これから {weather_text} {temp}℃"

with open("Weather.txt", "w", encoding="utf-8") as f:
    f.write(output)

print("出力完了:", output)

