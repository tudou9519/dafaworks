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
             '每天更新的 AI 免费资讯与 Agent 付费协议资讯，只收最新、最热、能直接用的。免费资料包关注 X 即可解锁。') + f"""
<div class="brand">DAFA WORKS</div>
<h1>每天一份能用的免费信息，<br>攒成一份能领的清单</h1>
<p class="sub">AI 免费额度、限免窗口、Agent 付费协议进展——每天核实、标来源、给直达链接。不凑数，不炒冷饭。</p>
<div class="stats">
<div class="stat"><b>{total_issues} 期</b><span>两刊累计</span></div>
<div class="stat"><b>{total_items} 条</b><span>已核实条目</span></div>
<div class="stat"><b>每天</b><span>上午更新</span></div>
</div>

<h2>免费资料包</h2>
<div class="card"><h3>📁 本周还能领的 AI 免费额度清单</h3>
<p>从 dafa 日报近 7 天存档里筛出的免费额度与限免，按日期倒序，附领取直达链接与避坑提醒。每天随日报刷新。</p>
<p class="lock">🔒 关注 X 免费解锁</p>
<button class="btn" onclick="openUnlock('packs/free-ai.html')">免费解锁</button></div>

<div class="card"><h3>📁 x402 真实结算与巨头动态案例库</h3>
<p>Agent 自己付钱买 API，到底跑通没有？收录生产日志、结算数据与巨头接入，每条标来源与日期。每天随日报刷新。</p>
<p class="lock">🔒 关注 X 免费解锁</p>
<button class="btn" onclick="openUnlock('packs/x402-cases.html')">免费解锁</button></div>

<h2>今日两刊（{today[5:]}）</h2>
<div class="card"><h3>dafa · {html.escape(dafa['title'])}</h3><ul>{top_items(dafa)}</ul>
<a class="btn ghost" href="https://dafa.loc.cc/">看完整一期 →</a></div>
<div class="card"><h3>x402 · {html.escape(x402['title'])}</h3><ul>{top_items(x402)}</ul>
<a class="btn ghost" href="https://x402.loc.cc/">看完整一期 →</a></div>

<dialog id="unlock"><h3 style="margin-top:0">免费解锁资料包</h3>
<p style="color:#5c6470;line-height:1.7">关注后清单直接打开。进度只存在你自己的设备上。</p>
<div class="step"><b>关注 X</b><br><a href="https://x.com/tudou9519" target="_blank" rel="noopener">@tudou9519</a>，每天的免费窗口先在 X 上提醒。<br>
<label><input type="checkbox" id="followed" onchange="document.getElementById('go').disabled=!this.checked"> 我已关注 @tudou9519</label></div>
<button class="btn" id="go" disabled onclick="location.href=window._pack">解锁清单</button>
<button class="btn ghost" onclick="document.getElementById('unlock').close()">先看看</button>
</dialog>
<script>
function openUnlock(pack){{
  if(localStorage.getItem('dafaworks-unlocked')==='1'){{location.href=pack;return;}}
  window._pack=pack;
  document.getElementById('go').addEventListener('click',function(){{localStorage.setItem('dafaworks-unlocked','1');}});
  document.getElementById('unlock').showModal();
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
    return head(title, desc) + f"""
<div class="brand">DAFA WORKS · 免费资料包</div>
<h1>{html.escape(title)}</h1>
<p class="sub">{intro}</p>
<p class="sub">共 {count} 条，更新于 {today}。窗口与额度以官方页面为准，领前看清有效期与是否自动转付费。</p>
{''.join(blocks)}
<p><a class="btn ghost" href="../">← 回首页</a></p>
{FOOTER}</main></body></html>""", count

free_ai, n1 = pack_page(
    '本周还能领的 AI 免费额度清单',
    '近 7 天 AI 免费额度、限免窗口与新户赠额清单，附直达链接，每天刷新。',
    '从 dafa · AI 免费资讯日报近 7 天存档汇总。每天上午随日报刷新，过期条目自动滚出。',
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
    '<url><loc>https://dafaworks.com/</loc></url>'
    '<url><loc>https://dafaworks.com/packs/free-ai.html</loc></url>'
    '<url><loc>https://dafaworks.com/packs/x402-cases.html</loc></url></urlset>\n')
print(f'index + packs 生成：free-ai {n1} 条，x402-cases {n2} 条，两刊共 {total_issues} 期 {total_items} 条，最新 {today}')
