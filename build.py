import csv
rows = list(csv.DictReader(open("kpis.csv")))
cur, prev = rows[-1], rows[-2]
# key, label, target column, format, higher is better
K = [("revenue_lakh","Revenue","revenue_target","₹{:.1f}L",True), ("orders","Orders","orders_target","{:,.0f}",True),
     ("margin_pct","Gross margin","margin_target","{:.1f}%",True), ("churn_pct","Churn","churn_target","{:.1f}%",False),
     ("csat","Satisfaction (of 5)","csat_target","{:.1f}",True)]
def status(v, t, up):
    gap = (v - t) / t * (1 if up else -1)   # positive means better than target
    return ("good", "✔ On target") if gap >= 0 else ("warn", "▲ Watch") if gap >= -.05 else ("bad", "✖ Alert")
cards = ""
for key, label, tk, fmt, up in K:
    v, t, p = float(cur[key]), float(cur[tk]), float(prev[key])
    cls, word = status(v, t, up)
    arrow = "↑" if v > p else "↓" if v < p else "→"
    cards += f'<div class="card {cls}">{label}<b>{fmt.format(v)}</b><small>Target {fmt.format(t)}<br>{arrow} from {fmt.format(p)}<br>{word}</small></div>'
def chart(title, key, tk):
    top = max(float(r[k]) for r in rows for k in (key, tk)) * 1.15
    s = f'<div class="box"><h2>{title}</h2><svg viewBox="0 0 360 170">'
    pts = []
    for i, r in enumerate(rows):
        x, h = 15 + i * 58, 130 * float(r[key]) / top
        s += f'<rect x="{x}" y="{145-h:.0f}" width="36" height="{h:.0f}" fill="#3b82f6"/><text x="{x+18}" y="{140-h:.0f}">{r[key]}</text><text x="{x+18}" y="162">{r["month"][5:]}</text>'
        pts.append(f"{x+18},{145-130*float(r[tk])/top:.0f}")
    return s + f'<polyline points="{" ".join(pts)}" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="6 4"/></svg></div>'
page = f"""<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Executive Dashboard</title><style>
body{{font-family:system-ui,sans-serif;background:#0f172a;color:#e2e8f0;margin:0 auto;max-width:1200px;padding:14px}}h1{{font-size:22px;margin:0 0 4px}}h2{{font-size:15px;margin:0 0 8px}}
.g{{display:grid;gap:10px;margin-top:10px;grid-template-columns:repeat(auto-fit,minmax(170px,1fr))}}.two{{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}}
.card,.box{{background:#1e293b;border-radius:10px;padding:12px}}.card b{{display:block;font-size:30px}}small{{color:#cbd5e1;line-height:1.6}}
.good{{border-top:5px solid #22c55e}}.warn{{border-top:5px solid #f59e0b}}.bad{{border-top:5px solid #ef4444}}
svg{{width:100%}}text{{fill:#e2e8f0;font-size:11px;text-anchor:middle}}li{{margin:5px 0;font-size:14px}}</style></head><body>
<h1>Executive Dashboard: November 2026</h1><small>Bottom line: revenue is almost on target, but churn and margin need action now. Simulated data.</small>
<div class="g">{cards}</div>
<div class="g two">{chart("Revenue (₹ lakh), dashed line = target","revenue_lakh","revenue_target")}{chart("Churn (%), dashed line = target","churn_pct","churn_target")}</div>
<div class="g two"><div class="box"><h2>Alerts</h2><ul><li>✖ Churn 5.6% against a 4.0% limit, up for three months</li><li>✖ Margin 19.4% against 22%, down since June</li><li>✖ Satisfaction 4.0 against 4.3</li></ul></div>
<div class="box"><h2>Comments and next actions</h2><ul><li>Call recently lost customers to find out why (Customer team)</li><li>Review discounts and supplier costs (Sales and Finance)</li><li>Check these again at next month's review</li></ul></div></div>
</body></html>"""
open("dashboard.html", "w", encoding="utf-8").write(page)
