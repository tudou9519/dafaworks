#!/usr/bin/env python3
"""生成 dafaworks.com 引流首页与资料包页。

内容源：同级目录 dafa-site / x402-site 的 issues/*.json（两刊每日任务维护）。
用法：python3 build.py   （在 dafaworks-site 目录下运行，生成后 git add/commit/push 发布）
"""
import json, glob, html, os, datetime

BASE = os.path.dirname(os.path.abspath(__file__))
WS = os.path.dirname(BASE)

def load(site):
    issues = []
    for p in sorted(glob.glob(os.path.join(WS, site, 'issues', '*.json'))):
        issues.append(json.load(open(p)))
    return issues

dafa_issues = load('dafa-site')
x402_issues = load('x402-site')
dafa, x402 = dafa_issues[-1], x402_issues[-1]
total_issues = len(dafa_issues) + len(x402_issues)
total_items = sum(len(i['items']) for i in dafa_issues + x402_issues)
today = dafa['date']
_cutoff=(datetime.date.fromisoformat(today)-datetime.timedelta(days=6)).isoformat()
free_items=sum(len(i['items']) for i in dafa_issues if i['date']>=_cutoff)

CSS = """
*{box-sizing:border-box}body{margin:0;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:#fbfaf8;color:#1a1d21}
main{max-width:760px;margin:0 auto;padding:56px 22px}.brand{letter-spacing:.18em;color:#b3541e;font-weight:700;font-size:14px}
h1{font-size:32px;line-height:1.35;margin:12px 0}.sub{color:#5c6470;line-height:1.75}
.stats{display:flex;gap:12px;margin:26px 0}.stat{flex:1;background:#fff;border:1px solid #e6e8ec;border-radius:14px;padding:16px;text-align:center}
.stat b{font-size:24px;display:block}.stat span{color:#5c6470;font-size:13px}
h2{margin:36px 0 14px;font-size:20px}.card{background:#fff;border:1px solid #e6e8ec;border-radius:16px;padding:22px;margin-bottom:16px}
.card h3{margin:0 0 8px;font-size:18px;line-height:1.5}.card p{color:#5c6470;line-height:1.7;margin:6px 0}
ul{line-height:1.9;padding-left:18px}.tag{background:#fdf0e6;color:#b3541e;border-radius:6px;padding:1px 7px;font-size:12px;font-weight:600;white-space:nowrap}
.btn{display:inline-block;background:#b3541e;color:#fff;border:0;border-radius:10px;padding:11px 20px;font-size:15px;cursor:pointer;text-decoration:none}
.btn:disabled{opacity:.45;cursor:not-allowed}.btn.ghost{background:#fff;color:#b3541e;border:1px solid #b3541e}
.lock{color:#5c6470;font-size:14px}
dialog{border:1px solid #e6e8ec;border-radius:18px;max-width:440px;width:92vw;padding:28px}dialog::backdrop{background:rgba(0,0,0,.45)}
.step{border:1px solid #e6e8ec;border-radius:12px;padding:14px 16px;margin:12px 0;line-height:1.7}
.meta{color:#5c6470;font-size:13.5px;line-height:1.65}.detail{line-height:1.8;color:#33383f}
footer{margin-top:44px;padding-top:20px;border-top:1px solid #e6e8ec;color:#5c6470;line-height:1.9;font-size:14px}
footer a{color:#1a1d21}
"""

FOOTER = """<footer>联系：<a href="mailto:support@dafaworks.com">support@dafaworks.com</a><br>
X：<a href="https://x.com/tudou9519">@tudou9519</a><br>© 2026 Dafa Works</footer>"""

def head(title, desc):
    return f"""<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="baidu-site-verification" content="codeva-t1dMDFFRKT">
<meta name="baidu-site-verification" content="codeva-1LqF6U7E8F">
<meta name="baidu-site-verification" content="codeva-EmovkkyW62">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<style>{CSS}</style></head><body><main>"""

def top_items(issue, n=3):
    return ''.join(
        f'<li><span class="tag">{html.escape(it["tag"])}</span> {html.escape(it["name"])}</li>'
        for it in issue['items'][:n])

index = head('Dafa Works — 免费 AI 情报与 Agent 支付日报',
             '每天更新的 AI 免费资讯与 Agent 付费协议资讯。完成两步免费解锁资料包：粘贴帖子链接 + 关注 X。') + f"""
<style>
body{{background:linear-gradient(135deg,#fdf3ec,#fbfaf8 55%,#eef4fb)}}
.win{{background:#fff;border:1px solid #f0ddd2;border-radius:22px;box-shadow:0 18px 50px rgba(179,84,30,.13);overflow:hidden;margin-top:10px}}
.winbar{{display:flex;align-items:center;gap:8px;padding:13px 18px;border-bottom:1px solid #f6e7dd;color:#5c6470;font-size:14px}}
.dot{{width:12px;height:12px;border-radius:50%}}
.winbody{{display:grid;grid-template-columns:1.25fr .85fr;gap:34px;padding:36px}}
@media(max-width:680px){{.winbody{{grid-template-columns:1fr;padding:24px}}}}
.stepnum{{display:inline-flex;width:26px;height:26px;border:1px solid #e6c9b8;border-radius:50%;align-items:center;justify-content:center;color:#b3541e;font-size:13px;margin-right:10px;vertical-align:middle}}
.steprow{{border-top:1px solid #f6e7dd;padding:22px 0 4px;margin-top:22px}}
.steprow h3{{margin:0 0 8px;font-size:18px}}.steprow p{{color:#5c6470;line-height:1.7;margin:0 0 14px 36px}}
.steprow .in{{margin-left:36px}}
input[type=text]{{width:100%;padding:13px 16px;border:1px solid #e6c9b8;border-radius:12px;font-size:15px;background:#fffaf6}}
.inside{{background:#fdf3ec;border:1px solid #f0ddd2;border-radius:18px;padding:26px;text-align:center;height:fit-content}}
.inside .folder{{font-size:52px}}.inside h3{{margin:8px 0}}
.bar{{height:8px;background:#f3ddcf;border-radius:99px;overflow:hidden;margin:16px 0}}
.bar i{{display:block;height:100%;width:0;background:#b3541e;border-radius:99px;transition:width .3s}}
.inside ul{{text-align:left;line-height:2;list-style:none;padding:0;margin:10px 0 20px}}
.inside .btn{{width:100%;padding:14px;font-size:16px;border-radius:99px}}
#content{{display:none}}
</style>
<div class="win">
<div class="winbar"><span class="dot" style="background:#f2a7bb"></span><span class="dot" style="background:#c9a7eb"></span><span class="dot" style="background:#8fd6c2"></span>
<span style="flex:1;text-align:center">免费资料包 · Dafa Works</span></div>
<div class="winbody">
<div>
<div class="brand">DAFA WORKS</div>
<h1 style="font-size:30px">近 7 天 AI 免费额度清单</h1>
<p class="sub">近 7 天 {free_items} 条已核实条目汇总的免费额度与限免，附截止时间和领取直达链接（含已收窗条目，领前看每条日期与截止时间）。完成下面两步，清单免费打开。进度只存在你自己的设备上。</p>

<div class="steprow"><h3><span class="stepnum">1</span>粘贴把你带到这里的帖子链接</h3>
<p>复制 @tudou9519 在 X 上发布的帖子链接粘贴到下面。其他账号的帖子不算。</p>
<div class="in"><input type="text" id="postlink" placeholder="https://x.com/tudou9519/status/..." oninput="check()"></div></div>

<div class="steprow"><h3><span class="stepnum">2</span>关注我的 X</h3>
<p>关注 @tudou9519，每天的免费窗口先在 X 上提醒，新清单也在那里首发。</p>
<div class="in"><a class="btn ghost" href="https://x.com/tudou9519" target="_blank" rel="noopener">在 X 上关注 ↗</a>
<p style="margin:14px 0 0"><label style="color:#5c6470"><input type="checkbox" id="followed" disabled onchange="check()"> 我已关注 @tudou9519</label></p></div></div>
</div>

<div class="inside"><div class="folder">📁</div><h3>里面有什么</h3>
<div class="bar"><i id="barfill"></i></div>
<p class="meta" id="progress">已完成 0 / 2 步</p>
<ul><li>🧡 近 7 天 AI 免费额度清单</li>
<li>🧡 x402 真实结算与巨头动态案例库</li>
<li>🧡 今日两刊完整一期入口</li></ul>
<button class="btn" id="unlockbtn" disabled onclick="unlock()">🔒 完成两步后解锁</button>
</div>
</div></div>

<div id="content">
<h2>免费资料包</h2>
<div class="card"><h3>📁 近 7 天 AI 免费额度清单</h3>
<p>从 dafa 日报近 7 天存档汇总，按日期倒序，附领取直达链接与避坑提醒，含已收窗条目、领前看日期截止。每天随日报刷新。</p>
<a class="btn" href="packs/free-ai.html">打开清单 →</a></div>
<div class="card"><h3>📁 x402 真实结算与巨头动态案例库</h3>
<p>生产日志、结算数据与巨头接入，每条标来源与日期。每天随日报刷新。</p>
<a class="btn" href="packs/x402-cases.html">打开案例库 →</a></div>
<h2>今日两刊（{today[5:]}）</h2>
<div class="card"><h3>dafa · {html.escape(dafa['title'])}</h3><ul>{top_items(dafa)}</ul>
<a class="btn ghost" href="https://dafa.loc.cc/">看完整一期 →</a></div>
<div class="card"><h3>x402 · {html.escape(x402['title'])}</h3><ul>{top_items(x402)}</ul>
<a class="btn ghost" href="https://x402.loc.cc/">看完整一期 →</a></div>
</div>

<script>
function step1(){{var v=document.getElementById('postlink').value.trim();
  return /x\.com\/tudou9519\/status\/\d+/.test(v);}}
function check(){{
  var s1=step1(), box=document.getElementById('followed');
  box.disabled=!s1; if(!s1) box.checked=false;
  var done=(s1?1:0)+(box.checked?1:0);
  document.getElementById('progress').textContent='已完成 '+done+' / 2 步';
  document.getElementById('barfill').style.width=(done*50)+'%';
  var btn=document.getElementById('unlockbtn');
  btn.disabled=done<2;
  btn.textContent=done<2?'🔒 完成两步后解锁':'解锁资料包 →';
}}
function unlock(){{
  localStorage.setItem('dafaworks-unlocked','1');
  document.getElementById('content').style.display='block';
  document.getElementById('content').scrollIntoView({{behavior:'smooth'}});
}}
if(localStorage.getItem('dafaworks-unlocked')==='1'){{
  document.getElementById('content').style.display='block';
}}
</script>
{FOOTER}</main></body></html>"""

def pack_page(title, desc, intro, issues, keep_tags=None, days=None):
    cutoff = None
    if days:
        cutoff = (datetime.date.fromisoformat(today) - datetime.timedelta(days=days-1)).isoformat()
    blocks, count = [], 0
    for issue in reversed(issues):
        if cutoff and issue['date'] < cutoff:
            continue
        rows = []
        for it in issue['items']:
            if keep_tags and it['tag'] not in keep_tags:
                continue
            count += 1
            rows.append(f"""<div class="card"><h3><span class="tag">{html.escape(it['tag'])}</span> {html.escape(it['name'])}</h3>
<p class="detail">{html.escape(it['detail'])}</p>
<p class="meta">{html.escape(it.get('meta',''))}<br>来源：{html.escape(it.get('source',''))} · {issue['date']}</p>
<a class="btn ghost" href="{html.escape(it['url'])}" target="_blank" rel="noopener">直达链接 →</a></div>""")
        if rows:
            blocks.append(f"<h2>{issue['date']}</h2>" + ''.join(rows))
    return head(title, desc).replace('<meta name="viewport"',
        '<meta name="robots" content="noindex">\n<meta name="viewport"') + f"""
<script>if(localStorage.getItem('dafaworks-unlocked')!=='1'){{location.replace('../');}}</script>
<div class="brand">DAFA WORKS · 免费资料包</div>
<h1>{html.escape(title)}</h1>
<p class="sub">{intro}</p>
<p class="sub">共 {count} 条，更新于 {today}。窗口与额度以官方页面为准，领前看清有效期与是否自动转付费。</p>
{''.join(blocks)}
<p><a class="btn ghost" href="../">← 回首页</a></p>
{FOOTER}</main></body></html>""", count

free_ai, n1 = pack_page(
    '近 7 天 AI 免费额度清单',
    '近 7 天 AI 免费额度、限免窗口与新户赠额清单，附直达链接，每天刷新。',
    '从 dafa · AI 免费资讯日报近 7 天存档汇总，含已收窗条目，每条看日期与截止时间。每天上午随日报刷新。',
    dafa_issues, days=7)

x402_cases, n2 = pack_page(
    'x402 真实结算与巨头动态案例库',
    'Agent 付费协议 x402 的真实结算日志、市场数据与巨头接入案例，标来源与日期。',
    '从 x402 · Agent 付费协议日报存档汇总，只收真实结算、市场数据、巨头接入与生态数据四类硬信号。',
    x402_issues, keep_tags={'真实结算', '市场数据', '巨头接入', '生态数据'})

os.makedirs(os.path.join(BASE, 'packs'), exist_ok=True)
open(os.path.join(BASE, 'index.html'), 'w').write(index)
open(os.path.join(BASE, 'packs', 'free-ai.html'), 'w').write(free_ai)
open(os.path.join(BASE, 'packs', 'x402-cases.html'), 'w').write(x402_cases)
open(os.path.join(BASE, 'sitemap.xml'), 'w').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    '<url><loc>https://dafaworks.com/</loc></url></urlset>\n')
print(f'index + packs 生成：free-ai {n1} 条，x402-cases {n2} 条，两刊共 {total_issues} 期 {total_items} 条，最新 {today}')
