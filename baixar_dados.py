import requests

URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"
resposta = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
resposta.raise_for_status()

with open("kev.json", "wb") as f:
    f.write(resposta.content)
print("kev.json salvo,", len(resposta.content) // 1024, "KB")