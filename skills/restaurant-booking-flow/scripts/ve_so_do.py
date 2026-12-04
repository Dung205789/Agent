#!/usr/bin/env python3
"""Vẽ sơ đồ luồng nhiều làn (swimlane activity diagram) ra SVG từ một file JSON.

Cách dùng:
    python3 ve_so_do.py luong.json so_do.svg [--png xem_truoc.png]

Cấu trúc JSON (xem thêm references/3_quy_uoc_so_do.md):
{
  "title": "Luồng đặt bàn tại ...",
  "lane_width": 360,                      # tuỳ chọn
  "lanes": [{"id": "KH", "name": "Khách hàng"}, ...],
  "nodes": [
    {"id": "S",  "lane": "KH", "type": "start"},
    {"id": "C1", "lane": "KH", "type": "action",   "text": "Yêu cầu đặt bàn"},
    {"id": "D1", "lane": "AG", "type": "decision", "text": "Hợp lệ?"},
    {"id": "A2", "lane": "AG", "type": "action",   "text": "...", "with": "C1"},   # cùng hàng với C1
    {"id": "E1", "lane": "KH", "type": "end"}
  ],
  "edges": [{"from": "C1", "to": "A1", "label": "tuỳ chọn"}],
  "note": "(*) chú thích cuối sơ đồ, tuỳ chọn"
}

Mỗi nút chiếm một hàng theo thứ tự trong danh sách, trừ khi có "with" (nằm cùng hàng với nút khác).
Thứ tự nút quyết định bố cục: đặt nút theo thứ tự diễn ra, đặt nút rẽ nhánh ngang hàng bằng "with".
Mũi tên được tự định tuyến vuông góc, tránh đi xuyên qua ô.
"""
import html
import json
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

FONT = 13
LH = 16
CW = 6.7          # bề rộng trung bình một ký tự ở cỡ 13
MARGIN = 38       # lề hai bên trong mỗi làn (để mũi tên đi vòng)
ROW_GAP = 46
TOP = 100


def wrap(text, width_px):
    out = []
    for para in str(text).split("\n"):
        out += textwrap.wrap(para, max(8, int(width_px / CW))) or [""]
    return out


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    lane_w = data.get("lane_width", 360)
    lanes = data["lanes"]
    lane_x = {}
    for i, ln in enumerate(lanes):
        lane_x[ln["id"]] = (10 + i * lane_w, 10 + (i + 1) * lane_w)
    return data, lanes, lane_x, lane_w


def layout(data, lane_x, lane_w):
    nodes = {}
    rows = []          # danh sách hàng, mỗi hàng là list id
    row_of = {}
    for n in data["nodes"]:
        nid = n["id"]
        if nid in nodes:
            raise SystemExit(f"Trùng id nút: {nid}")
        if n["lane"] not in lane_x:
            raise SystemExit(f"Nút {nid} thuộc làn không tồn tại: {n['lane']}")
        t = n.get("type", "action")
        x0, x1 = lane_x[n["lane"]]
        cx = (x0 + x1) / 2
        if t == "action":
            w = lane_w - 2 * MARGIN
            lines = wrap(n.get("text", ""), w - 22)
            h = len(lines) * LH + 20
        elif t == "decision":
            w = min(lane_w - 2 * MARGIN, 210)
            lines = wrap(n.get("text", ""), w * 0.55)
            h = max(64, len(lines) * LH + 40)
        elif t in ("start", "end"):
            w = h = 24
            lines = []
        else:
            raise SystemExit(f"Loại nút không hợp lệ ở {nid}: {t}")
        node = dict(id=nid, lane=n["lane"], type=t, lines=lines, w=w, h=h, cx=cx)
        nodes[nid] = node
        if "with" in n:
            if n["with"] not in row_of:
                raise SystemExit(f"Nút {nid}: 'with' trỏ tới nút chưa khai báo phía trên: {n['with']}")
            r = row_of[n["with"]]
            rows[r].append(nid)
        else:
            r = len(rows)
            rows.append([nid])
        row_of[nid] = r
    y = TOP
    row_top = []
    for r, ids in enumerate(rows):
        rh = max(nodes[i]["h"] for i in ids)
        row_top.append(y)
        for i in ids:
            n = nodes[i]
            n["y"] = y + (rh - n["h"]) / 2
            n["x"] = n["cx"] - n["w"] / 2
            n["cy"] = y + rh / 2
            n["row"] = r
        y += rh + ROW_GAP
    return nodes, rows, y


def anchor(n, side):
    if side == "t":
        return (n["cx"], n["y"])
    if side == "b":
        return (n["cx"], n["y"] + n["h"])
    if side == "l":
        return (n["x"], n["cy"])
    return (n["x"] + n["w"], n["cy"])


def seg_hits_rect(p, q, r, pad=3):
    x0, y0, x1, y1 = r[0] - pad, r[1] - pad, r[2] + pad, r[3] + pad
    if p[0] == q[0]:  # dọc
        x = p[0]
        a, b = sorted((p[1], q[1]))
        return x0 < x < x1 and a < y1 and b > y0
    y = p[1]
    a, b = sorted((p[0], q[0]))
    return y0 < y < y1 and a < x1 and b > x0


def path_cost(pts, nodes, skip, used):
    cost = 0
    for i in range(len(pts) - 1):
        p, q = pts[i], pts[i + 1]
        if p == q:
            continue
        for nid, n in nodes.items():
            if nid in skip:
                continue
            if seg_hits_rect(p, q, (n["x"], n["y"], n["x"] + n["w"], n["y"] + n["h"])):
                cost += 1000
        # trùng với đoạn đã vẽ
        for (u, v) in used:
            if p[0] == q[0] == u[0] == v[0] and abs(p[0] - u[0]) < 1:
                a, b = sorted((p[1], q[1]))
                c, d = sorted((u[1], v[1]))
                if min(b, d) - max(a, c) > 4:
                    cost += 400
            if p[1] == q[1] == u[1] == v[1]:
                a, b = sorted((p[0], q[0]))
                c, d = sorted((u[0], v[0]))
                if min(b, d) - max(a, c) > 4:
                    cost += 400
        cost += abs(p[0] - q[0]) + abs(p[1] - q[1])
    cost += 25 * (len(pts) - 2)
    return cost


def route(s, t, nodes, lane_x, used, lane_order, starts=None):
    cands = []
    sx, sy = s["cx"], s["cy"]
    tx, ty = t["cx"], t["cy"]
    s_right = tx > sx
    # cùng hàng: thẳng ngang
    if s["row"] == t["row"]:
        a = anchor(s, "r" if s_right else "l")
        b = anchor(t, "l" if s_right else "r")
        cands.append([a, b])
    # cùng cột: thẳng dọc
    if abs(sx - tx) < 1 and s["row"] != t["row"]:
        if t["row"] > s["row"]:
            cands.append([anchor(s, "b"), anchor(t, "t")])
        else:
            cands.append([anchor(s, "t"), anchor(t, "b")])
    # chữ L: ngang từ cạnh S rồi dọc vào đỉnh / đáy T
    if abs(sx - tx) >= 1:
        a = anchor(s, "r" if s_right else "l")
        if t["row"] > s["row"]:
            cands.append([a, (tx, a[1]), anchor(t, "t")])
        elif t["row"] < s["row"]:
            cands.append([a, (tx, a[1]), anchor(t, "b")])
        # dọc từ S rồi ngang vào cạnh T
        b = anchor(t, "l" if s_right else "r")
        if t["row"] > s["row"]:
            cands.append([anchor(s, "b"), (sx, b[1]), b])
        elif t["row"] < s["row"]:
            cands.append([anchor(s, "t"), (sx, b[1]), b])
    # chữ Z qua khe ngang ngay trên T
    if t["row"] > s["row"]:
        my = t["y"] - ROW_GAP / 2
        cands.append([anchor(s, "b"), (sx, my), (tx, my), anchor(t, "t")])
    # đi vòng qua hành lang dọc (lề làn)
    xs = set()
    for lid in lane_order:
        x0, x1 = lane_x[lid]
        for k in (1, 2, 3, 4):
            xs.add(x0 + 9 * k)
            xs.add(x1 - 9 * k)
    for cx_ in xs:
        sa = anchor(s, "r" if cx_ > sx else "l")
        ta = anchor(t, "r" if cx_ > tx else "l")
        cands.append([sa, (cx_, sa[1]), (cx_, ta[1]), ta])
    best = None
    for c in cands:
        # bỏ điểm trùng
        pts = [c[0]]
        for p in c[1:]:
            if p != pts[-1]:
                pts.append(p)
        cost = path_cost(pts, nodes, {s["id"], t["id"]}, used)
        if starts is not None and (s["id"], pts[0]) in starts:
            cost += 300   # ưu tiên mỗi ngả ra một đỉnh khác nhau
        if best is None or cost < best[0]:
            best = (cost, pts)
    return best[1]


def render(data, lanes, lane_x, lane_w, nodes, height):
    W = 20 + lane_w * len(lanes)
    note = data.get("note")
    H = int(height + (40 if note else 10))
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         f'font-family="Arial, Helvetica, sans-serif">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="9" markerHeight="9" '
         'orient="auto"><path d="M0,0 L10,5 L0,10" fill="none" stroke="#333" stroke-width="1.5"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<rect x="10" y="8" width="{W - 20}" height="{H - 16}" fill="none" stroke="#222" stroke-width="1.2"/>',
         f'<line x1="10" y1="54" x2="{W - 10}" y2="54" stroke="#222"/>',
         f'<text x="{W / 2}" y="38" text-anchor="middle" font-size="18" font-weight="700">'
         f'{html.escape(data.get("title", ""))}</text>',
         f'<line x1="10" y1="90" x2="{W - 10}" y2="90" stroke="#222"/>']
    for ln in lanes:
        x0, x1 = lane_x[ln["id"]]
        o.append(f'<text x="{(x0 + x1) / 2}" y="77" text-anchor="middle" font-size="14">{html.escape(ln["name"])}</text>')
        if x0 > 10:
            o.append(f'<line x1="{x0}" y1="54" x2="{x0}" y2="{H - 8}" stroke="#222"/>')
    used = []
    labels = []
    starts = set()
    order = [ln["id"] for ln in lanes]
    for e in data["edges"]:
        if e["from"] not in nodes or e["to"] not in nodes:
            raise SystemExit(f"Mũi tên trỏ tới nút không tồn tại: {e}")
        pts = route(nodes[e["from"]], nodes[e["to"]], nodes, lane_x, used, order, starts)
        starts.add((e["from"], pts[0]))
        for i in range(len(pts) - 1):
            used.append((pts[i], pts[i + 1]))
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        o.append(f'<path d="{d}" fill="none" stroke="#333" stroke-width="1.2" marker-end="url(#ar)"/>')
        if e.get("label"):
            p, q = pts[0], pts[1]
            if p[0] == q[0]:
                lx, ly = p[0] + 6, p[1] + (16 if q[1] > p[1] else -6)
            else:
                lx = (p[0] + q[0]) / 2 - len(e["label"]) * 3.2
                lx = max(min(p[0], q[0]) + 4, lx)
                ly = p[1] - 6
            tw = len(e["label"]) * 6.5
            lx = max(14, min(lx, W - 14 - tw))   # không cho nhãn tràn ra ngoài khung
            if len(e["label"]) > 24:
                print(f"Cảnh báo: nhãn dài, dễ đè hình: {e['from']} -> {e['to']} \"{e['label']}\" (nên dưới 24 ký tự)")
            for _ in range(6):
                if any(abs(ly - b) < 14 and lx < a + bw and a < lx + tw for a, b, bt in labels for bw in [len(bt) * 6.5]):
                    ly += 15
                else:
                    break
            labels.append((lx, ly, e["label"]))
    for n in nodes.values():
        x, y, w, h, cx, cy = n["x"], n["y"], n["w"], n["h"], n["cx"], n["cy"]
        if n["type"] == "action":
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#fff" stroke="#333" stroke-width="1.2"/>')
            left = any(l.lstrip().startswith(("-", "•")) for l in n["lines"])
            for j, l in enumerate(n["lines"]):
                ty = y + 10 + LH * (j + 0.85)
                if left:
                    o.append(f'<text x="{x + 12}" y="{ty}" font-size="{FONT}" xml:space="preserve">{html.escape(l)}</text>')
                else:
                    o.append(f'<text x="{cx}" y="{ty}" font-size="{FONT}" text-anchor="middle">{html.escape(l)}</text>')
        elif n["type"] == "decision":
            o.append(f'<path d="M{cx},{y} L{x + w},{cy} L{cx},{y + h} L{x},{cy} Z" fill="#fff" stroke="#333" stroke-width="1.2"/>')
            n0 = len(n["lines"])
            for j, l in enumerate(n["lines"]):
                ty = cy - (n0 - 1) * LH / 2 + j * LH + 4
                o.append(f'<text x="{cx}" y="{ty}" font-size="12" text-anchor="middle">{html.escape(l)}</text>')
        elif n["type"] == "start":
            o.append(f'<circle cx="{cx}" cy="{cy}" r="11" fill="#222"/>')
        else:
            o.append(f'<circle cx="{cx}" cy="{cy}" r="12" fill="#fff" stroke="#333" stroke-width="1.2"/>'
                     f'<circle cx="{cx}" cy="{cy}" r="7" fill="#fff" stroke="#333" stroke-width="1.2"/>')
    for lx, ly, t in labels:
        tw = len(t) * 6.5
        o.append(f'<rect x="{lx - 2}" y="{ly - 12}" width="{tw + 4}" height="15" fill="#fff" opacity="0.85"/>')
        o.append(f'<text x="{lx}" y="{ly}" font-size="12" font-weight="700">{html.escape(t)}</text>')
    if note:
        o.append(f'<text x="24" y="{H - 22}" font-size="12" font-style="italic" fill="#444">{html.escape(note)}</text>')
    o.append("</svg>")
    return "\n".join(o), W, H


def check(data, nodes):
    """Kiểm tra sơ đồ đủ luồng: mọi nút có đường vào/ra hợp lý, rẽ nhánh có nhãn."""
    warn = []
    out = {k: [] for k in nodes}
    inc = {k: 0 for k in nodes}
    for e in data["edges"]:
        out[e["from"]].append(e)
        inc[e["to"]] += 1
    starts = [k for k, n in nodes.items() if n["type"] == "start"]
    if len(starts) != 1:
        warn.append(f"Cần đúng 1 điểm bắt đầu, đang có {len(starts)}")
    for k, n in nodes.items():
        if n["type"] == "end":
            if out[k]:
                warn.append(f"{k}: điểm kết thúc không được có mũi tên đi ra")
            continue
        if not out[k]:
            warn.append(f"{k}: không có mũi tên đi ra (ngả cụt)")
        if n["type"] != "start" and inc[k] == 0:
            warn.append(f"{k}: không có mũi tên đi vào (không tới được)")
        if n["type"] == "decision":
            if len(out[k]) < 2:
                warn.append(f"{k}: rẽ nhánh nhưng chỉ có {len(out[k])} ngả ra")
            for e in out[k]:
                if not e.get("label"):
                    warn.append(f"{k} -> {e['to']}: ngả rẽ thiếu nhãn điều kiện")
    # mọi nút phải tới được một điểm kết thúc
    ends = {k for k, n in nodes.items() if n["type"] == "end"}
    can = set(ends)
    changed = True
    while changed:
        changed = False
        for k in nodes:
            if k not in can and any(e["to"] in can for e in out[k]):
                can.add(k)
                changed = True
    for k in nodes:
        if k not in can:
            warn.append(f"{k}: không có đường nào dẫn tới điểm kết thúc")
    return warn


def to_png(svg_path, png_path, W, H):
    node = shutil.which("node")
    if not node:
        print("Không có node để xuất PNG, bỏ qua bước xem trước.")
        return
    js = f"""
const {{ chromium }} = require('playwright'); const fs = require('fs');
(async () => {{
  const b = await chromium.launch({{args:['--disable-gpu']}});
  const p = await b.newPage({{viewport:{{width:{W},height:{H}}}}});
  await p.setContent('<html><body style="margin:0">' + fs.readFileSync({json.dumps(str(svg_path))}, 'utf8') + '</body></html>');
  await p.screenshot({{path:{json.dumps(str(png_path))}, fullPage:true}});
  await b.close();
}})().catch(e => {{ console.error(e.message); process.exit(1); }});
"""
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    r = subprocess.run([node, f.name], capture_output=True, text=True)
    if r.returncode:
        print("Xuất PNG lỗi (cần playwright cho node):", r.stderr.strip()[:300])
    else:
        print("Đã xuất ảnh xem trước:", png_path)


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    png = None
    if "--png" in args:
        i = args.index("--png")
        png = args[i + 1]
        args = args[:i] + args[i + 2:]
    src, dst = args[0], args[1]
    data, lanes, lane_x, lane_w = load(src)
    nodes, rows, height = layout(data, lane_x, lane_w)
    svg, W, H = render(data, lanes, lane_x, lane_w, nodes, height)
    Path(dst).write_text(svg, encoding="utf-8")
    print(f"Đã vẽ {dst}: {len(nodes)} nút, {len(data['edges'])} mũi tên, {W}x{H}px")
    warns = check(data, nodes)
    if warns:
        print("CẢNH BÁO độ đủ của luồng:")
        for w in warns:
            print("  -", w)
    else:
        print("Kiểm tra luồng: mọi nút tới được điểm kết thúc, mọi rẽ nhánh có nhãn.")
    if png:
        to_png(Path(dst).resolve(), Path(png).resolve(), W, H)


if __name__ == "__main__":
    main()
