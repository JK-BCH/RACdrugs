#!/usr/bin/env python3
"""근거 찾기. 결과는 화면에 나온다(파일로 남기려면 > refs/_src/X/이름.txt).

    src.py pm "검색어" [n]      PubMed 검색 -> PMID·연도·저널·제목·DOI·PMCID
    src.py abs PMID [PMID ...]  초록 전문
    src.py full PMCID           PMC 공개 본문(텍스트)
    src.py lib "정규식" [n]     litdb 요약 라이브러리에서 제목·DOI·id 찾기(제목+본문)
    src.py libget ID            요약 한 편 전체
"""
import html
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request

E = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
LIB = pathlib.Path("D:/Litdb/.claude/worktrees/bridge-cse_01W1GxH156d8kqbi2TpwsjvU/exports/summaries.json")


def get(url):
    err = None
    for k in range(7):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return r.read().decode("utf-8", "replace")
        except Exception as ex:
            err = ex
            time.sleep(1.5 * (k + 1))
    sys.exit(f"가져오기 실패: {err}")


def strip(s):
    s = re.sub(r"<(ref-list|table-wrap-foot)[\s\S]*?</\1>", "", s)
    s = re.sub(r"</(p|tr|title|sec|caption)>", "\n", s)
    s = re.sub(r"</t[dh]>", " | ", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", s))


def main():
    cmd, args = sys.argv[1], sys.argv[2:]
    if cmd == "pm":
        n = args[1] if len(args) > 1 else "10"
        q = urllib.parse.urlencode({"db": "pubmed", "term": args[0], "retmax": n, "sort": "relevance", "retmode": "json"})
        ids = json.loads(get(E + "esearch.fcgi?" + q), strict=False)["esearchresult"].get("idlist")
        if not ids:
            sys.exit("0건")
        time.sleep(0.5)
        res = json.loads(get(E + "esummary.fcgi?db=pubmed&retmode=json&id=" + ",".join(ids)), strict=False)["result"]
        for i in ids:
            r = res[i]
            x = {a["idtype"]: a["value"] for a in r["articleids"]}
            print(f"{i} | {r['pubdate'][:4]} | {r['source']} | {r['title']} | doi {x.get('doi', '-')} | {x.get('pmc', '-')}")
    elif cmd == "abs":
        print(get(E + "efetch.fcgi?db=pubmed&rettype=abstract&retmode=text&id=" + ",".join(args)))
    elif cmd == "full":
        t = strip(get(E + "efetch.fcgi?db=pmc&id=" + args[0].replace("PMC", "")))
        print(t if len(t) > 6000 else "본문 없음(초록만 공개): " + t[:500])
    else:
        data = json.loads(LIB.read_text(encoding="utf-8"))
        data = data if isinstance(data, list) else list(data.values())
        if cmd == "libget":
            for p in data:
                if str(p.get("id")) == args[0]:
                    print(json.dumps(p, ensure_ascii=False, indent=1))
        else:
            rx, n = re.compile(args[0], re.I), int(args[1]) if len(args) > 1 else 15
            hits = []
            for p in data:
                body = json.dumps(p, ensure_ascii=False)
                c = len(rx.findall(body)) + 20 * len(rx.findall(str(p.get("title"))))
                if c:
                    hits.append((c, p))
            hits.sort(key=lambda h: -h[0])
            print(len(hits), "건")
            for c, p in hits[:n]:
                print(f"{p.get('id')} | {p.get('year')} | {p.get('journal')} | {p.get('title')} | doi {p.get('doi')}")


main()
