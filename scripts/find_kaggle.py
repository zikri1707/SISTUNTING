import urllib.request, json, sys

sys.stdout.reconfigure(encoding='utf-8')
repos = [
    'Mufidz04/Stunting-Indonesia',
    'danielndrw/StuntingIndonesia',
    'kmyafi/Stunting-Analysis-Indonesia',
    'cordelliasumantiw/Delli_Thesis'
]

for repo in repos:
    url = f"https://api.github.com/repos/{repo}/contents"
    headers = {"User-Agent": "Mozilla/5.0"}
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            for item in json.loads(resp.read().decode()):
                if item['name'].endswith('.csv') or item['name'].endswith('.xlsx'):
                    print(repo, "=>", item['name'], "=>", item['download_url'])
    except Exception as e:
        print(repo, "Error:", e)
