# 英語版 hoi-yotei-en.html を、日本語版 hoi-yotei.html から作る（中身は一つ。訳は hoi_en.js が表示の直前に当てる）
import re, time
src = open('hoi-yotei.html', encoding='utf-8').read()
out = src.replace('<html lang="ja">', '<html lang="en">', 1)
assert '<html lang="en">' in out
out = re.sub(r'<title>[^<]*</title>', '<title>Hōi Yotei-chō — Nine Star Ki Planner</title>', out, count=1)
out = re.sub(r'<meta name="description" content="[^"]*">',
  '<meta name="description" content="A planner that lays each day\'s Nine Star Ki direction chart over your plans. Import your Google or iPhone calendar and check the charts against your own past. Solar terms within one minute of Japan\'s national observatory.">', out, count=1)
v = time.strftime('%Y%m%d%H%M')
# 訳の仕組みは、本文より先に読み込む
out = out.replace('<head>', f'<head>\n<script src="hoi_en.js?v={v}"></script>', 1)
out = out.replace('<a class="lang-link" href="hoi-yotei-en.html" hreflang="en" lang="en" translate="no">English</a>',
                  '<a class="lang-link" href="hoi-yotei.html" hreflang="ja" lang="ja" translate="no">日本語</a>', 1)
out = out.replace('content: "今年";', 'content: "this year";', 1)
# 日本語の解説ページへのリンクには（日本語）と分かるように
assert '<a class="small-link" href="tokusho.html">' in out
out = out.replace('<a class="small-link" href="tokusho.html">', '<a class="small-link" href="tokusho-en.html">', 1)
EN = 'https://yymm77.github.io/seimei-kagaku/hoi-yotei-en.html'
JA = 'https://yymm77.github.io/seimei-kagaku/hoi-yotei.html'
def rep(a, b):
    global out
    assert out.count(a) == 1, (out.count(a), a[:60])
    out = out.replace(a, b)
rep(f'<link rel="canonical" href="{JA}">', f'<link rel="canonical" href="{EN}">')
rep(f'<meta property="og:url" content="{JA}">', f'<meta property="og:url" content="{EN}">')
rep('<meta property="og:locale" content="ja_JP">', '<meta property="og:locale" content="en_US">')
out = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Hōi Yotei-chō — Nine Star Ki Planner">', out, count=1)
out = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Not something to believe, but something to check: lay your own past events beside each day\'s Nine Star Ki chart. Today and the past 30 days are free.">', out, count=1)
out = re.sub(r'<meta property="og:site_name" content="[^"]*">', '<meta property="og:site_name" content="Nissho Research">', out, count=1)
out = re.sub(r'(<script type="application/ld\+json">\n).*?(\n</script>)', lambda m: m.group(1) + '{"@context":"https://schema.org","@type":"WebApplication","@id":"' + EN + '#app","name":"Hōi Yotei-chō","alternateName":"方位予定帖","url":"' + EN + '","applicationCategory":"LifestyleApplication","operatingSystem":"Web browser","inLanguage":"en","description":"A planner that lays each day\'s Nine Star Ki direction chart over your plans.","offers":[{"@type":"Offer","name":"Free: plans, and charts for today and the past 30 days","price":"0","priceCurrency":"JPY"},{"@type":"Offer","name":"One year from purchase, no automatic renewal","price":"1000","priceCurrency":"JPY"}],"publisher":{"@type":"Organization","name":"Nissho Research Co., Ltd."}}' + m.group(2), out, count=1, flags=re.S)
out = out.replace('href="hoi-yotei-kaisetsu.html"', 'href="almanac-batting-average.html"')
open('hoi-yotei-en.html', 'w', encoding='utf-8').write(out)
print('hoi-yotei-en.html', len(out))
