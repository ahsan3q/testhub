# Minimal YouTube page scraper (public pages, ytInitialData). usage:
#   ytscrape.py channel <@handle|UCid> [n]   -> JSON list of {id,title,views,age_days}
#   ytscrape.py search "<query>" [n] [sp]     -> JSON list incl. channel
import sys, json, re, urllib.request, urllib.parse, time

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

def get(url):
    for i in range(3):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode("utf-8", "ignore")
        except Exception as e:
            time.sleep(5 * (i + 1))
    return ""

def initial(html):
    m = re.search(r"var ytInitialData = (\{.*?\});</script>", html, re.S)
    return json.loads(m.group(1)) if m else {}

def views(t):
    if not t: return 0
    t = t.replace(",", "").lower()
    m = re.search(r"([\d.]+)\s*([km]?)", t)
    if not m: return 0
    v = float(m.group(1)); return int(v * {"k": 1e3, "m": 1e6, "": 1}[m.group(2)])

def age(t):
    if not t: return None
    m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year|mo|w|d|y|h|min|s)\b", t or "")
    if not m: m = re.search(r"(\d+)\s*(second|minute|hour|day|week|month|year)", t or "")
    if not m: return None
    u = m.group(2); u = {"mo": "month", "w": "week", "d": "day", "y": "year", "h": "hour", "min": "minute", "s": "second"}.get(u, u)
    n = int(m.group(1)); mult = {"second": 1/86400, "minute": 1/1440, "hour": 1/24, "day": 1, "week": 7, "month": 30, "year": 365}[u]
    return round(n * mult, 2)

def walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key: yield v
            else: yield from walk(v, key)
    elif isinstance(o, list):
        for x in o: yield from walk(x, key)

def txt(x):
    if not x: return ""
    if "simpleText" in x: return x["simpleText"]
    return "".join(r.get("text", "") for r in x.get("runs", []))

def lockup(v):
    # new lockupViewModel format
    out = {"id": v.get("contentId")}
    md = v.get("metadata", {}).get("lockupMetadataViewModel", {})
    out["title"] = md.get("title", {}).get("content", "")
    parts = re.findall(r'"content": "([^"]{0,60})"', json.dumps(md))[1:]
    out["views"] = next((views(p) for p in parts if re.fullmatch(r"[\d.,]+\s*[KMB]?( views?)?", p.strip())), 0)
    out["age_days"] = next((age(p) for p in parts if "ago" in p), None)
    return out

def channel(h, n=60):
    base = f"https://www.youtube.com/{h}" if h.startswith("@") else f"https://www.youtube.com/channel/{h}"
    d = initial(get(base + "/videos"))
    res = []
    for v in walk(d, "videoRenderer"):
        res.append({"id": v.get("videoId"), "title": txt(v.get("title")), "views": views(txt(v.get("viewCountText"))),
                    "age_days": age(txt(v.get("publishedTimeText")))})
    if not res:
        for v in walk(d, "lockupViewModel"):
            res.append(lockup(v))
    subs = ""
    for s in walk(d, "subscriberCountText"):
        subs = txt(s); break
    if not subs:
        m = re.search(r'"([\d.]+[KM]?) subscribers"', json.dumps(d))
        subs = m.group(1) if m else ""
    return {"handle": h, "subs": subs, "videos": res[:n]}

def search(q, n=40, sp="EgIIBA%3D%3D"):  # default: this month
    d = initial(get("https://www.youtube.com/results?search_query=" + urllib.parse.quote(q) + (f"&sp={sp}" if sp else "")))
    res = []
    for v in walk(d, "videoRenderer"):
        res.append({"id": v.get("videoId"), "title": txt(v.get("title")), "views": views(txt(v.get("viewCountText"))),
                    "age_days": age(txt(v.get("publishedTimeText"))), "channel": txt(v.get("ownerText")), "cid": next(iter(walk(v.get("ownerText", {}), "browseId")), ""),
                    "len": txt(v.get("lengthText"))})
    return res[:n]

if __name__ == "__main__":
    if sys.argv[1] == "channel":
        print(json.dumps(channel(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 60), ensure_ascii=False))
    else:
        print(json.dumps(search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 40, sys.argv[4] if len(sys.argv) > 4 else "EgIIBA%3D%3D"), ensure_ascii=False))
