import requests
import pandas as pd
import time

queries = [
    "IoT security",
    "encryption",
    "cybersecurity",
    "embedded systems",
    "sensor data"
]

datasets = []

for query in queries:
    start = 0       
    rows = 1000   

    while True:
        url = f"https://catalog.data.gov/api/3/action/package_search?q={query}&start={start}&rows={rows}"
        response = requests.get(url)
        if response.status_code != 200:
            print(f"توقف بسبب خطأ في الاتصال عند query={query}, start={start}")
            break

        data = response.json()
        results = data['result']['results']

        if not results:  # إذا خلصت النتائج نخرج من الحلقة
            print(f"انتهت النتائج عند query={query}, start={start}")
            break

        for item in results:
            datasets.append({
                "Query": query,
                "Title": item['title'],
                "Organization": item.get('organization', {}).get('title', ''),
                "Description": item.get('notes', ''),
                "URL": item['url']
            })

        print(f"تم استخراج query={query}, start={start}")
        start += rows   # ننتقل للصفحة التالية
        time.sleep(1)  # لتجنب الحظر

# حفظ البيانات
df = pd.DataFrame(datasets)
df.to_csv("IoT_CyberSecurity_Data_Full.csv", index=False, encoding='utf-8-sig')

print("تم حفظ جميع النتائج في IoT_CyberSecurity_Data_Full.csv ")
print("عدد النتائج:", len(datasets))
