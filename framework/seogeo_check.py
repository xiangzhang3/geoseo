#!/usr/bin/env python3
"""
seogeo_check.py — 自有 SEO/GEO 框架 v1 的本地只读检查脚本（自写，Python 标准库，零依赖）

用法:
  python3 seogeo_check.py <域名或URL> [--sample N] [--siblings a.com,b.com]
                          [--indexnow-key KEY] [--delay 0.4] [--out 前缀] [--json]

- 只发 GET/HEAD 之外的请求？不会：只发 GET，不提交任何内容，不调用任何搜索引擎接口。
- 按框架六层输出：L1 收录基础 / L2 提交与推送(只检查前置条件) / L3 内容与结构 /
  L4 GEO·AI 引用 / L5 监测(只做快照，便于前后对比) / L6 多站点关系。
- 每项给出 PASS / WARN / FAIL / INFO / MANUAL（需人工或 GSC/GA 数据）和证据。
- 借鉴思路（未复制代码）：带证据的 pass/fail 收录基础检查、区分"搜索型"与"训练型" AI 爬虫、
  用不同爬虫 UA 探测 WAF 拦截、软 404 探测、sitemap 抽样。检查项与判定为本框架自定。

局限：伪造爬虫 UA 的探测只能说明"服务器对这个 UA 字符串怎么响应"，不能证明真实爬虫
（按 IP 验证）一定被放行或拦截；真实抓取情况以 GSC/Bing Webmaster 的抓取统计为准。
"""
import argparse, gzip, json, re, sys, time, uuid, datetime
import urllib.request, urllib.error, urllib.parse
from html.parser import HTMLParser
from urllib import robotparser
import xml.etree.ElementTree as ET

BROWSER_UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36 seogeo-check/1.0"
BOTS = {  # name: (UA, 类型)
    "Googlebot": ("Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)", "搜索"),
    "Bingbot": ("Mozilla/5.0 (compatible; bingbot/2.0; +http://www.bing.com/bingbot.htm)", "搜索"),
    "Baiduspider": ("Mozilla/5.0 (compatible; Baiduspider/2.0; +http://www.baidu.com/search/spider.html)", "搜索"),
    "OAI-SearchBot": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; OAI-SearchBot/1.0; +https://openai.com/searchbot", "AI搜索"),
    "ChatGPT-User": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko); compatible; ChatGPT-User/1.0; +https://openai.com/bot", "AI搜索(用户触发)"),
    "PerplexityBot": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; PerplexityBot/1.0; +https://perplexity.ai/perplexitybot)", "AI搜索"),
    "Claude-SearchBot": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; Claude-SearchBot/1.0; +https://www.anthropic.com)", "AI搜索"),
    "GPTBot": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; GPTBot/1.2; +https://openai.com/gptbot)", "AI训练"),
    "ClaudeBot": ("Mozilla/5.0 AppleWebKit/537.36 (KHTML, like Gecko; compatible; ClaudeBot/1.0; +https://www.anthropic.com)", "AI训练"),
    "Google-Extended": ("Google-Extended", "AI训练(robots 令牌)"),
    "Bytespider": ("Mozilla/5.0 (Linux; Android 5.0) AppleWebKit/537.36 (KHTML, like Gecko) Mobile Safari/537.36 (compatible; Bytespider; https://zhanzhang.toutiao.com/)", "AI训练"),
}
SEARCH_BOTS = [b for b, v in BOTS.items() if v[1].startswith(("搜索", "AI搜索"))]
SOFT_ERR = re.compile(r"(temporarily unavailable|are loading\b|is loading\b|failed to load|something went wrong|暂时无法|加载中|稍后再试|服务异常)", re.I)
CHALLENGE = re.compile(r"(cf-chl|challenge-platform|Just a moment\.\.\.|captcha)", re.I)

LAYERS = [
    ("L1", "收录基础"),
    ("L2", "提交与推送（只查前置条件）"),
    ("L3", "内容与结构"),
    ("L4", "GEO / AI 引用"),
    ("L5", "监测与迭代"),
    ("L6", "多站点关系"),
]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a, **k):
        return None


_noredir = urllib.request.build_opener(NoRedirect)
REQ_COUNT = [0]


def fetch(url, ua=BROWSER_UA, timeout=20, max_redirects=6, max_bytes=3_000_000, accept_lang=None, attempt=0):
    """跟随重定向并记录跳转链。返回 dict。"""
    chain = []
    cur = url
    for _ in range(max_redirects + 1):
        REQ_COUNT[0] += 1
        h = {"User-Agent": ua, "Accept": "*/*", "Accept-Encoding": "gzip"}
        if accept_lang:
            h["Accept-Language"] = accept_lang
        req = urllib.request.Request(cur, headers=h)
        t0 = time.time()
        try:
            resp = _noredir.open(req, timeout=timeout)
            status, headers, raw = resp.status, resp.headers, resp.read(max_bytes)
        except urllib.error.HTTPError as e:
            status, headers = e.code, e.headers
            try:
                raw = e.read(max_bytes)
            except Exception:
                raw = b""
        except Exception as e:
            if attempt == 0:
                time.sleep(2)
                return fetch(url, ua, timeout + 10, max_redirects, max_bytes, accept_lang, attempt=1)
            return {"url": url, "status": 0, "final_url": cur, "chain": chain, "headers": {}, "body": "", "error": repr(e)[:200], "ms": int((time.time()-t0)*1000)}
        hd = {k.lower(): v for k, v in headers.items()}
        if hd.get("content-encoding", "").lower() == "gzip":
            try:
                raw = gzip.decompress(raw)
            except Exception:
                pass
        if status in (301, 302, 303, 307, 308) and hd.get("location"):
            nxt = urllib.parse.urljoin(cur, hd["location"])
            chain.append((cur, status, nxt))
            cur = nxt
            continue
        return {"url": url, "status": status, "final_url": cur, "chain": chain, "headers": hd,
                "body": raw.decode("utf-8", errors="replace"), "error": None, "ms": int((time.time()-t0)*1000)}
    return {"url": url, "status": -1, "final_url": cur, "chain": chain, "headers": {}, "body": "", "error": "too many redirects", "ms": 0}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = None; self._in_title = False
        self.meta = {}  # name/property -> content (first)
        self.canonicals = []; self.hreflang = []
        self.html_lang = None
        self.h1 = []; self._h1 = None
        self.links = []  # (href, rel)
        self.jsonld = []; self._in_ld = False; self._ld_buf = []
        self.text = []; self._skip = 0
        self._in_body = False

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "title" and self.title is None:
            self._in_title = True; self.title = ""
        elif tag == "meta":
            key = (a.get("name") or a.get("property") or "").lower()
            if key and key not in self.meta:
                self.meta[key] = a.get("content", "")
        elif tag == "link":
            rel = a.get("rel", "").lower().split()
            if "canonical" in rel:
                self.canonicals.append(a.get("href", ""))
            if "alternate" in rel and a.get("hreflang"):
                self.hreflang.append((a["hreflang"], a.get("href", "")))
        elif tag == "h1":
            self._h1 = ""
        elif tag == "a" and a.get("href"):
            self.links.append((a["href"], a.get("rel", "").lower()))
        elif tag == "script":
            if a.get("type", "").lower() == "application/ld+json":
                self._in_ld = True; self._ld_buf = []
            else:
                self._skip += 1
        elif tag in ("style", "noscript", "template", "svg"):
            self._skip += 1
        elif tag == "body":
            self._in_body = True

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1" and self._h1 is not None:
            self.h1.append(re.sub(r"\s+", " ", self._h1).strip()); self._h1 = None
        elif tag == "script":
            if self._in_ld:
                self._in_ld = False; self.jsonld.append("".join(self._ld_buf))
            elif self._skip:
                self._skip -= 1
        elif tag in ("style", "noscript", "template", "svg") and self._skip:
            self._skip -= 1

    def handle_data(self, d):
        if self._in_title:
            self.title += d
        if self._in_ld:
            self._ld_buf.append(d)
        if self._h1 is not None:
            self._h1 += d
        if self._in_body and not self._skip:
            self.text.append(d)


def parse(html):
    p = PageParser()
    try:
        p.feed(html)
    except Exception:
        pass
    return p


def word_count(parts):
    t = " ".join(parts)
    latin = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-\.]*", t))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", t))
    return latin + cjk // 2  # 粗略：两个汉字约折一个词


def norm(u):
    if not u:
        return u
    p = urllib.parse.urlsplit(u.strip())
    path = p.path or "/"
    if path != "/" and path.endswith("/"):
        path = path[:-1]
    return urllib.parse.urlunsplit((p.scheme.lower(), p.netloc.lower(), path, p.query, ""))


def host_of(u):
    return urllib.parse.urlsplit(u).netloc.lower()


def jsonld_types(blocks):
    types, orgs, errors = [], [], 0
    def walk(o):
        if isinstance(o, list):
            for x in o: walk(x)
        elif isinstance(o, dict):
            t = o.get("@type")
            ts = t if isinstance(t, list) else ([t] if t else [])
            types.extend(str(x) for x in ts)
            if any(str(x) in ("Organization", "NewsMediaOrganization", "Corporation") for x in ts):
                orgs.append(o)
            for k, v in o.items():
                if k != "@type" and isinstance(v, (dict, list)):
                    walk(v)
    for b in blocks:
        try:
            walk(json.loads(b))
        except Exception:
            errors += 1
    return types, orgs, errors


def parse_sitemap(body):
    """返回 (kind, locs, lastmod_count, news_alts[(loc, lang, href)])"""
    try:
        root = ET.fromstring(body.encode("utf-8"))
    except Exception as e:
        return "invalid", [], 0, [], str(e)[:120]
    tag = root.tag.split("}")[-1]
    locs, lm, alts = [], 0, []
    for child in root:
        loc = None; has_lm = False
        for el in child.iter():
            t = el.tag.split("}")[-1]
            if t == "loc" and loc is None and el.text:
                loc = el.text.strip()
            elif t == "lastmod":
                has_lm = True
            elif t == "link" and el.get("hreflang"):
                alts.append((loc, el.get("hreflang"), el.get("href", "")))
        if loc:
            locs.append(loc)
            if has_lm:
                lm += 1
    return ("index" if tag == "sitemapindex" else "urlset"), locs, lm, alts, None


class Report:
    def __init__(self, site):
        self.site = site
        self.items = []
        self.snapshot = {}

    def add(self, layer, cid, prio, name, status, evidence):
        self.items.append({"layer": layer, "id": cid, "priority": prio, "check": name, "status": status, "evidence": evidence})


def run(target, sample=12, siblings=(), indexnow_key=None, delay=0.4, extra_paths=()):
    if not target.startswith("http"):
        target = "https://" + target
    R = Report(target)
    pause = lambda: time.sleep(delay)

    # ---------- 首页与主机规范化 ----------
    home = fetch(target)
    base = home["final_url"] if home["status"] == 200 else target
    origin = "{0.scheme}://{0.netloc}".format(urllib.parse.urlsplit(base))
    host = host_of(origin)
    bare = host[4:] if host.startswith("www.") else host
    R.snapshot["final_home"] = base

    if home["status"] == 200:
        R.add("L1", "F01", "P0", "首页返回 200", "PASS", f"{target} → {base}，HTTP 200，{home['ms']}ms，跳转 {len(home['chain'])} 次")
    else:
        R.add("L1", "F01", "P0", "首页返回 200", "FAIL", f"{target} → HTTP {home['status']} {home['error'] or ''}")

    variants = [f"http://{bare}/", f"http://www.{bare}/", f"https://{bare}/", f"https://www.{bare}/"]
    bad = []
    for v in variants:
        pause()
        r = fetch(v)
        hh = sum(1 for a, st_, b in r["chain"] if (urllib.parse.urlsplit(a).netloc, urllib.parse.urlsplit(a).scheme) != (urllib.parse.urlsplit(b).netloc, urllib.parse.urlsplit(b).scheme))
        if r["status"] != 200 or host_of(r["final_url"]) != host or hh > 1:
            bad.append(f"{v} → HTTP {r['status']} {r['final_url']}（共 {len(r['chain'])} 跳，其中换主机/协议 {hh} 跳：{' → '.join([r['chain'][0][0]] + [x[2] for x in r['chain']]) if r['chain'] else ''}）")
    R.add("L1", "F02", "P1", "http/https、www/裸域 统一到一个规范主机（≤1 跳）", "PASS" if not bad else "WARN",
          "四个变体都在 ≤1 次换主机/协议跳转后到达规范主机 " + host + "（之后的语言路径跳转不计入）" if not bad else "；".join(bad))

    hp = parse(home["body"]) if home["status"] == 200 else parse("")

    # ---------- robots ----------
    pause()
    rb = fetch(origin + "/robots.txt")
    robots_txt = rb["body"] if rb["status"] == 200 else ""
    rp = robotparser.RobotFileParser()
    rp.parse(robots_txt.splitlines())
    declared = re.findall(r"(?im)^\s*sitemap:\s*(\S+)", robots_txt)
    if rb["status"] != 200:
        R.add("L1", "F03", "P0", "robots.txt 可访问", "WARN", f"/robots.txt → HTTP {rb['status']}（没有 robots 默认全部允许，但无法声明 sitemap）")
    elif not rp.can_fetch("*", origin + "/"):
        R.add("L1", "F03", "P0", "robots.txt 可访问且未封首页", "FAIL", "robots.txt 禁止抓取首页")
    else:
        R.add("L1", "F03", "P0", "robots.txt 可访问且未封首页", "PASS", f"HTTP 200，{len(robots_txt)} 字符")
    R.add("L2", "S01", "P1", "robots.txt 声明 Sitemap", "PASS" if declared else "WARN",
          "声明：" + ", ".join(declared) if declared else "robots.txt 中没有 Sitemap 行")

    # ---------- 首页可收录性 / canonical / 服务端正文 ----------
    mr = hp.meta.get("robots", "")
    xr = home["headers"].get("x-robots-tag", "")
    if "noindex" in (mr + " " + xr).lower():
        R.add("L1", "F04", "P0", "首页没有 noindex", "FAIL", f"meta robots='{mr}' X-Robots-Tag='{xr}'")
    else:
        R.add("L1", "F04", "P0", "首页没有 noindex", "PASS", f"meta robots='{mr or '（无）'}' X-Robots-Tag='{xr or '（无）'}'")
    if len(hp.canonicals) == 1:
        c = urllib.parse.urljoin(base, hp.canonicals[0])
        ok = host_of(c) == host
        R.add("L1", "F05", "P0", "首页 canonical 存在且指向规范主机", "PASS" if ok else "FAIL", f"canonical={c}" + ("" if ok else f"（主机与 {host} 不同）"))
    elif not hp.canonicals:
        R.add("L1", "F05", "P0", "首页 canonical 存在且指向规范主机", "WARN", "首页没有 canonical")
    else:
        R.add("L1", "F05", "P0", "首页 canonical 存在且指向规范主机", "WARN", f"多个 canonical：{hp.canonicals}")
    wc = word_count(hp.text)
    st = "PASS" if wc >= 150 else ("WARN" if wc >= 50 else "FAIL")
    R.add("L1", "F06", "P0", "首页服务端原始 HTML 含正文（不执行 JS）", st,
          f"原始 HTML 正文约 {wc} 词，H1={hp.h1[:2]}（阈值：≥150 PASS，50–149 WARN，<50 FAIL）")
    R.snapshot["home_words"] = wc

    # ---------- 软 404 ----------
    pause()
    nf = fetch(origin + "/seogeo-check-" + uuid.uuid4().hex[:10])
    if nf["status"] in (404, 410):
        R.add("L1", "F07", "P1", "不存在的地址返回 404/410（无软 404）", "PASS", f"随机不存在路径 → HTTP {nf['status']}")
    else:
        R.add("L1", "F07", "P1", "不存在的地址返回 404/410（无软 404）", "FAIL" if nf["status"] == 200 else "WARN", f"随机不存在路径 → HTTP {nf['status']} {nf['final_url']}")

    # ---------- sitemap ----------
    sm_urls = list(declared) or [origin + "/sitemap.xml"]
    extra_sm = [origin + p for p in ("/sitemap.xml", "/news-sitemap.xml", "/sitemap_index.xml")]
    for e in extra_sm:
        if e in sm_urls:
            continue
        pause()
        rr = fetch(e)
        if rr["status"] == 200 and parse_sitemap(rr["body"])[0] in ("index", "urlset"):
            sm_urls.append(e)
    all_locs, sm_info, per_sm = [], [], []
    news_alts_all = []
    for sm in sm_urls:
        pause()
        s = fetch(sm)
        if s["status"] != 200:
            sm_info.append((sm, s["status"], 0, 0, "unreachable"))
            continue
        kind, locs, lm, alts, err = parse_sitemap(s["body"])
        if kind == "index":
            child_total = 0; child_lm = 0
            for ch in locs[:10]:
                pause()
                cs = fetch(ch)
                if cs["status"] == 200:
                    k2, l2, lm2, a2, _ = parse_sitemap(cs["body"])
                    all_locs += l2; child_total += len(l2); child_lm += lm2; news_alts_all += a2
                else:
                    sm_info.append((ch, cs["status"], 0, 0, "child unreachable"))
            sm_info.append((sm, 200, child_total, child_lm, f"index({len(locs)} 个子 sitemap)"))
            per_sm.append(list(all_locs))
        elif kind == "urlset":
            all_locs += locs
            news_alts_all += alts
            sm_info.append((sm, 200, len(locs), lm, "urlset"))
            per_sm.append(locs)
        else:
            sm_info.append((sm, 200, 0, 0, "invalid xml: " + (err or "")))
    ok_sm = [x for x in sm_info if x[1] == 200 and x[2] > 0]
    R.add("L1", "F08", "P0", "sitemap 可访问且含 URL", "PASS" if ok_sm and len(ok_sm) == len([x for x in sm_info if "child" not in x[4]]) else ("WARN" if ok_sm else "FAIL"),
          "；".join(f"{u} HTTP {st_} {n} 个 URL，{l} 个有 lastmod，{k}" for u, st_, n, l, k in sm_info))
    normal = [x for x in sm_info if "index" not in x[4] and "child" not in x[4] and "news-sitemap" not in x[0]]
    total = sum(x[2] for x in normal)
    with_lm = sum(x[3] for x in normal)
    R.add("L1", "F09", "P2", "sitemap 带 lastmod（news-sitemap 不计）", "PASS" if total and with_lm == total else "WARN",
          f"{with_lm}/{total} 个 URL 有 lastmod")
    R.snapshot["sitemap_urls"] = len(set(all_locs))
    import collections as _c
    comp = _c.Counter()
    for l in dict.fromkeys(all_locs):
        seg = [x for x in urllib.parse.urlsplit(l).path.strip("/").split("/") if x]
        if seg and seg[0] in ("en", "zh", "fil", "ja", "ko"):
            seg = seg[1:]
        k = "(home)" if not seg else (seg[0] + ("/*" if len(seg) > 1 else ""))
        comp[k] += 1
    R.add("L1", "F18", "P2", "sitemap 路径构成（人工对照：应收录的内容类型是否都在）", "INFO",
          "，".join(f"{k} {v}" for k, v in comp.most_common()))
    foreign = sorted({l for l in all_locs if host_of(l) != host})
    R.add("L1", "F10", "P1", "sitemap 中的 URL 都在规范主机上", "PASS" if not foreign else "WARN",
          "全部在 " + host if not foreign else f"{len(foreign)} 个不在 {host}：{foreign[:3]}")
    dups = [len(l) - len(set(l)) for l in per_sm]
    R.add("L1", "F11", "P2", "同一 sitemap 内无重复 URL", "WARN" if any(dups) else "PASS", f"各 sitemap 内重复数：{dups}（不同 sitemap 之间重复列出同一 URL 属正常，不计）")

    if news_alts_all:
        mism = []
        for loc, lang, href in news_alts_all:
            if lang.lower() == "x-default":
                continue
            seg = urllib.parse.urlsplit(href).path.strip("/").split("/")[0].lower()
            if seg != lang.lower().split("-")[0]:
                mism.append((loc, lang, href))
        R.add("L3", "C06", "P1", "sitemap 中 hreflang alternate 的语言与目标路径语言一致", "PASS" if not mism else "FAIL",
              f"{len(news_alts_all)} 个 alternate，{len(mism)} 个不一致" + (f"；例：{mism[:2]}" if mism else ""))

    # ---------- 抽样页面 ----------
    uniq = []
    for l in all_locs:
        if l not in uniq and norm(l) != norm(base):
            uniq.append(l)
    picks = []
    if uniq:
        step = max(1, len(uniq) // sample)
        picks = uniq[::step][:sample]
    for ep in extra_paths:
        full = urllib.parse.urljoin(origin + "/", ep)
        if full not in picks:
            picks.append(full)
    pages = []
    for u in picks:
        pause()
        r = fetch(u)
        p = parse(r["body"]) if r["status"] == 200 else parse("")
        pages.append((u, r, p))
    if pages:
        non200 = [f"{u}→{r['status']}" for u, r, p in pages if r["status"] != 200]
        R.add("L1", "F12", "P0", f"sitemap 抽样页面返回 200（{len(pages)} 个）", "PASS" if not non200 else "FAIL", "全部 200" if not non200 else "；".join(non200))
        blocked = [u for u, r, p in pages if not rp.can_fetch("*", u)]
        R.add("L1", "F13", "P0", "sitemap 抽样页面未被 robots 禁止", "PASS" if not blocked else "FAIL", "无" if not blocked else str(blocked[:5]))
        noidx = [u for u, r, p in pages if "noindex" in (p.meta.get("robots", "") + r["headers"].get("x-robots-tag", "")).lower()]
        R.add("L1", "F14", "P1", "sitemap 抽样页面没有 noindex", "PASS" if not noidx else "WARN", "无" if not noidx else f"{len(noidx)} 个 noindex：{noidx[:5]}")
        canon_bad = []
        for u, r, p in pages:
            if r["status"] != 200:
                continue
            if not p.canonicals:
                canon_bad.append(f"{u}（无 canonical）")
            elif norm(urllib.parse.urljoin(u, p.canonicals[0])) != norm(r["final_url"]):
                canon_bad.append(f"{u}→canonical {p.canonicals[0]}")
        R.add("L1", "F15", "P1", "抽样页面 canonical 自引用", "PASS" if not canon_bad else "WARN", "全部自引用" if not canon_bad else f"{len(canon_bad)} 个：{canon_bad[:5]}")
        thin = [(u, word_count(p.text)) for u, r, p in pages if r["status"] == 200 and word_count(p.text) < 80]
        R.add("L1", "F16", "P0", "抽样页面服务端原始 HTML 含正文（≥80 词）", "PASS" if not thin else "WARN", "全部达标" if not thin else f"{len(thin)} 个偏少：{thin[:6]}")
        soft = []
        for u, r, p in list(pages) + [(base, home, hp)]:
            if r["status"] != 200:
                continue
            vis = " ".join(p.text)
            m = SOFT_ERR.search(vis)
            if m and word_count(p.text) < 400:
                soft.append(f"{u}（可见文字含「{m.group(0)}」，约 {word_count(p.text)} 词）")
            elif m:
                soft.append(f"{u}（可见文字含「{m.group(0)}」，正文约 {word_count(p.text)} 词，需人工看）")
        R.add("L1", "F17", "P0", "没有以 200 返回的故障/加载中页面（软故障）", "PASS" if not soft else "WARN", "未发现" if not soft else "；".join(soft[:6]))
        titles = {}
        for u, r, p in [(base, home, hp)] + pages:
            if r["status"] == 200:
                titles.setdefault((p.title or "").strip(), []).append(u)
        dt = {t: us for t, us in titles.items() if len(us) > 1}
        nodesc = [u for u, r, p in [(base, home, hp)] + pages if r["status"] == 200 and not p.meta.get("description")]
        noh1 = [u for u, r, p in [(base, home, hp)] + pages if r["status"] == 200 and len(p.h1) != 1]
        R.add("L3", "C01", "P1", "标题唯一", "PASS" if not dt else "WARN", "无重复" if not dt else f"重复标题：{[(t[:50], us[:3]) for t, us in list(dt.items())[:3]]}")
        R.add("L3", "C02", "P1", "有 meta description", "PASS" if not nodesc else "WARN", "全部有" if not nodesc else f"{len(nodesc)} 个缺失：{nodesc[:4]}")
        R.add("L3", "C03", "P2", "每页恰好一个 H1", "PASS" if not noh1 else "WARN", "全部恰好一个" if not noh1 else f"{len(noh1)} 个不是一个 H1：{noh1[:4]}")
        internal = [sum(1 for h, rel in p.links if not h.startswith(("http", "mailto:", "tel:", "#")) or host_of(urllib.parse.urljoin(u, h)) == host) for u, r, p in [(base, home, hp)] + pages if r["status"] == 200]
        R.add("L3", "C04", "P1", "页面有服务端内链（<a href>）", "PASS" if internal and min(internal) >= 3 else "WARN",
              f"各页内链数 最少 {min(internal) if internal else 0} / 最多 {max(internal) if internal else 0}")
        R.snapshot["sample_pages"] = len(pages)

    # ---------- 多语言 ----------
    hl = hp.hreflang
    if hl:
        langs = [l for l, _ in hl]
        R.add("L3", "C05", "P1", "首页 hreflang（多语言）", "PASS" if "x-default" in [l.lower() for l in langs] else "WARN",
              f"{len(hl)} 个：{langs}" + ("" if "x-default" in [l.lower() for l in langs] else "（缺 x-default）"))
    else:
        R.add("L3", "C05", "P2", "首页 hreflang（多语言）", "INFO", f"首页没有 hreflang；html lang={hp.html_lang}")

    # ---------- 结构化数据 ----------
    types, orgs, errs = jsonld_types(hp.jsonld)
    all_types = set(types)
    for u, r, p in pages:
        t2, o2, e2 = jsonld_types(p.jsonld)
        all_types |= set(t2); errs += e2
    R.add("L3", "C07", "P1", "JSON-LD 结构化数据存在且可解析", "FAIL" if errs else ("PASS" if hp.jsonld else "WARN"),
          f"首页 {len(hp.jsonld)} 块，解析错误 {errs}；全站抽样出现的类型：{sorted(all_types) or '无'}")
    if orgs:
        same = []
        for o in orgs:
            s = o.get("sameAs") or []
            same += s if isinstance(s, list) else [s]
        R.add("L4", "G04", "P1", "Organization 实体与 sameAs", "PASS" if same else "WARN",
              f"首页 Organization {len(orgs)} 个，sameAs={same or '无'}")
    else:
        R.add("L4", "G04", "P1", "Organization 实体与 sameAs", "WARN", "首页 JSON-LD 中没有 Organization")

    # ---------- L4 GEO ----------
    bot_robots = {}
    for b in BOTS:
        bot_robots[b] = rp.can_fetch(b, origin + "/") if rb["status"] == 200 else True
    blocked_search = [b for b in SEARCH_BOTS if not bot_robots[b]]
    blocked_train = [b for b in BOTS if b not in SEARCH_BOTS and not bot_robots[b]]
    R.add("L4", "G01", "P0", "robots.txt 放行搜索型与 AI 搜索型爬虫", "PASS" if not blocked_search else "FAIL",
          "全部放行：" + ", ".join(SEARCH_BOTS) if not blocked_search else "被禁止：" + ", ".join(blocked_search))
    R.add("L4", "G02", "P2", "robots.txt 对 AI 训练型爬虫的态度（策略选择，非对错）", "INFO",
          ("禁止：" + ", ".join(blocked_train) if blocked_train else "全部放行") + "；训练型爬虫是否放行由你们决定，不影响 AI 搜索引用")
    probe_bad, probe_lines = [], []
    base_len = len(home["body"])
    for b in BOTS:
        if b == "Google-Extended":
            continue
        pause()
        r = fetch(origin + "/", ua=BOTS[b][0])
        ch = bool(CHALLENGE.search(r["body"][:20000]))
        flag = r["status"] != 200 or ch
        if flag and b in SEARCH_BOTS:
            probe_bad.append(b)
        probe_lines.append(f"{b}:{r['status']}{' 疑似验证页' if ch else ''}")
    R.add("L4", "G03", "P0", "用爬虫 UA 请求首页未被拦截（WAF/CDN 层）", "PASS" if not probe_bad else "FAIL",
          " ".join(probe_lines) + ("；搜索型被拦：" + ",".join(probe_bad) if probe_bad else "") + "（伪造 UA 探测，仅供参考）")
    pause()
    ll = fetch(origin + "/llms.txt")
    is_html = ll["body"].lstrip()[:15].lower().startswith(("<!doctype", "<html"))
    if ll["status"] == 200 and not is_html and ll["body"].lstrip().startswith("#"):
        R.add("L4", "G05", "P2", "llms.txt 存在且为文本", "PASS", f"HTTP 200，{len(ll['body'])} 字符，开头：{ll['body'].strip().splitlines()[0][:60]}")
    elif ll["status"] == 200:
        R.add("L4", "G05", "P2", "llms.txt 存在且为文本", "WARN", f"HTTP 200 但内容{'是 HTML 页面' if is_html else '不是以 # 开头的 Markdown'}")
    elif ll["status"] >= 500:
        R.add("L4", "G05", "P1", "llms.txt 存在且为文本", "FAIL", f"HTTP {ll['status']}（服务器错误）")
    else:
        R.add("L4", "G05", "P2", "llms.txt 存在且为文本", "WARN", f"HTTP {ll['status']}（没有 llms.txt）")
    R.snapshot["llms_status"] = ll["status"]
    R.add("L4", "G06", "P1", "可引用内容结构（定义句、问答式小标题、表格、数据与日期、来源）", "MANUAL", "需人工抽看核心页面；脚本不判断内容质量")

    # ---------- L2 提交前置条件 ----------
    if indexnow_key:
        pause()
        k = fetch(f"{origin}/{indexnow_key}.txt")
        ok = k["status"] == 200 and k["body"].strip() == indexnow_key
        R.add("L2", "S02", "P1", "IndexNow key 文件可访问且内容等于 key", "PASS" if ok else "FAIL", f"/{indexnow_key}.txt → HTTP {k['status']}，内容{'匹配' if k['body'].strip() == indexnow_key else '不匹配'}")
    else:
        R.add("L2", "S02", "P2", "IndexNow key 文件", "INFO", "未提供 --indexnow-key，未检查")
    R.add("L2", "S03", "P1", "GSC / Bing Webmaster / 百度资源平台 验证与 sitemap 提交状态", "MANUAL", "需在各平台后台或 GSC 只读接口查看；脚本不访问、不提交")
    for sm in sm_urls:
        pass
    pause()
    rss_found = []
    feed_links = re.findall(r'<link[^>]+type="application/(?:rss|atom)\+xml"[^>]*>', home["body"])
    feed_paths = []
    for fl in feed_links:
        m = re.search(r'href="([^"]+)"', fl)
        if m:
            feed_paths.append(urllib.parse.urljoin(base, m.group(1)))
    for path in feed_paths[:3] or [origin + p for p in ("/rss.xml", "/feed.xml", "/feed")]:
        pause()
        r = fetch(path if path.startswith("http") else origin + path)
        if r["status"] == 200 and re.search(r"<(rss|feed)\b", r["body"][:2000]):
            rss_found.append(f"{path}（{len(re.findall(r'<(item|entry)\b', r['body']))} 条）")
    R.add("L2", "S04", "P2", "RSS/Atom（可选的分发与发现渠道）", "INFO", "；".join(rss_found) if rss_found else "未发现 RSS/Atom")

    # ---------- L6 多站点 ----------
    sibs = [s.lower().replace("www.", "") for s in siblings if s.lower().replace("www.", "") != bare]
    if sibs:
        found = {}
        for u, r, p in [(base, home, hp)] + pages:
            for h, rel in p.links:
                full = urllib.parse.urljoin(u, h)
                hb = host_of(full).replace("www.", "")
                if hb in sibs:
                    key = (hb, full)
                    found.setdefault(key, {"from": set(), "nofollow": "nofollow" in rel, "hops": None})
                    found[key]["from"].add(urllib.parse.urlsplit(u).path or "/")
        redir = []
        for (hb, full), info in list(found.items())[:8]:
            pause()
            rr = fetch(full)
            info["hops"] = len(rr["chain"])
            if rr["chain"]:
                redir.append(f"{full} → {len(rr['chain'])} 跳到 {rr['final_url']}")
        lines = [f"{full}（出现于 {len(i['from'])} 个抽样页，{'nofollow' if i['nofollow'] else 'follow'}，{i['hops']} 跳）" for (hb, full), i in found.items()]
        missing = [s for s in sibs if not any(hb == s for hb, _ in found)]
        st = "WARN" if redir else "INFO"
        R.add("L6", "X01", "P2", "指向兄弟站点的链接", st,
              ("；".join(lines) if lines else "抽样页面未发现兄弟站点链接") + (f"；未链接到：{missing}" if missing else "") + (f"；有跳转：{redir}" if redir else ""))
    canon_cross = [c for c in hp.canonicals if host_of(urllib.parse.urljoin(base, c)).replace('www.', '') not in ("", bare)]
    R.add("L6", "X02", "P0", "没有跨域 canonical（禁止强绑定）", "PASS" if not canon_cross else "FAIL", "首页 canonical 在本站" if not canon_cross else str(canon_cross))

    # ---------- L5 ----------
    R.add("L5", "M01", "P1", "GSC 收录、展示、点击；GA 自然搜索与 AI 引荐流量", "MANUAL", "需 GSC/GA 只读数据，脚本不获取")
    R.snapshot["requests"] = REQ_COUNT[0]
    R.snapshot["checked_at"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M (UTC+8)")
    return R


def to_md(R):
    cnt = {}
    for it in R.items:
        cnt[it["status"]] = cnt.get(it["status"], 0) + 1
    out = [f"# SEO/GEO 只读检查：{R.site}", "",
           f"检查时间：{R.snapshot.get('checked_at')}；请求数：{R.snapshot.get('requests')}；sitemap URL 数：{R.snapshot.get('sitemap_urls')}；首页原始正文约 {R.snapshot.get('home_words')} 词", "",
           "汇总：" + "，".join(f"{k} {v}" for k, v in sorted(cnt.items())), ""]
    for code, name in LAYERS:
        items = [i for i in R.items if i["layer"] == code]
        if not items:
            continue
        out += [f"## {code} {name}", "", "| ID | 优先级 | 检查项 | 结果 | 证据 |", "|---|---|---|---|---|"]
        for i in items:
            ev = str(i["evidence"]).replace("|", "\\|").replace("\n", " ")
            out.append(f"| {i['id']} | {i['priority']} | {i['check']} | {i['status']} | {ev} |")
        out.append("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="自有 SEO/GEO 框架 v1 只读检查")
    ap.add_argument("target")
    ap.add_argument("--sample", type=int, default=12)
    ap.add_argument("--siblings", default="")
    ap.add_argument("--indexnow-key", default=None)
    ap.add_argument("--delay", type=float, default=0.4)
    ap.add_argument("--paths", default="", help="额外检查的路径，逗号分隔，例如 /en/analysis")
    ap.add_argument("--out", default=None, help="输出前缀，写 <前缀>.md 和 <前缀>.json")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    R = run(a.target, a.sample, [s.strip() for s in a.siblings.split(",") if s.strip()], a.indexnow_key, a.delay, [x.strip() for x in a.paths.split(",") if x.strip()])
    md = to_md(R)
    if a.out:
        open(a.out + ".md", "w").write(md)
        json.dump({"site": R.site, "snapshot": R.snapshot, "items": R.items}, open(a.out + ".json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({"site": R.site, "snapshot": R.snapshot, "items": R.items}, ensure_ascii=False, indent=1) if a.json else md)


if __name__ == "__main__":
    main()
