import urllib.request
import json
from datetime import datetime, timedelta, timezone

# 福島県須賀川市の緯度・経度
LAT = 37.2872
LON = 140.3725

# 自動リンク化を防ぐためにパーツを結合して正しいAPIのURLを作成
p1 = "https://"
p2 = "api."
p3 = "open-meteo"
p4 = ".com/v1/forecast?"
query = f"latitude={LAT}&longitude={LON}&hourly=weather_code,temperature_2m&timezone=Asia%2FTokyo&forecast_days=2"
url = p1 + p2 + p3 + p4 + query

req = urllib.request.urlopen(url)
data = json.loads(req.read().decode("utf-8"))

# 日本時間の現在時刻から3時間後の文字列を作る
JST = timezone(timedelta(hours=9))
target_time = datetime.now(JST) + timedelta(hours=3)
target_str = target_time.strftime("%Y-%m-%dT%H:00")

# 3時間後のデータを検索
times = data["hourly"]["time"]
codes = data["hourly"]["weather_code"]
temps = data["hourly"]["temperature_2m"]

index = times.index(target_str)
w_code = codes[index]
temp = round(temps[index])

# 天気コードを日本語に変換
def code_to_japanese(c):
    if c == 0 or c == 1:
        return "晴れ"
    elif c == 2 or c == 3:
        return "くもり"
    elif c == 45 or c == 48:
        return "霧"
    elif (51 <= c <= 67) or (80 <= c <= 82):
        return "雨"
    elif (71 <= c <= 77) or (85 <= c <= 86):
        return "雪"
    elif c >= 95:
        return "雷雨"
    else:
        return "くもり"

weather_text = code_to_japanese(w_code)
output = f"これから {weather_text} {temp}℃"

with open("Weather.txt", "w", encoding="utf-8") as f:
    f.write(output)

print("出力完了:", output)

