import requests

res = requests.get("https://magictool.ai/tool/online-notepad/tr/")

print("Status Code:", res.status_code)
#print("Response Text:", res.text)

try:
    data = res.json()
    print(data)
except Exception as e:
    print("JSON Decode Hatası:", e)
