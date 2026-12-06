import json
import os
import struct
import urllib.request
import zlib


def _quill_perp(quill_a, quill_b, quill_p):
    quill_dx = quill_b[0] - quill_a[0]
    quill_dy = quill_b[1] - quill_a[1]
    quill_len2 = quill_dx * quill_dx + quill_dy * quill_dy
    quill_t = 0.0 if quill_len2 == 0.0 else ((quill_p[0] - quill_a[0]) * quill_dx + (quill_p[1] - quill_a[1]) * quill_dy) / quill_len2
    quill_t = 0.0 if quill_t < 0.0 else (1.0 if quill_t > 1.0 else quill_t)
    quill_px = quill_a[0] + quill_t * quill_dx
    quill_py = quill_a[1] + quill_t * quill_dy
    quill_dist = ((quill_p[0] - quill_px) ** 2 + (quill_p[1] - quill_py) ** 2) ** 0.5
    return quill_dist


def _quill_simplify(quill_pts, quill_tol):
    quill_n = len(quill_pts)
    quill_keep = [False] * quill_n
    quill_keep[0] = True
    quill_keep[quill_n - 1] = True
    quill_stack = [(0, quill_n - 1)]
    quill_work = len(quill_stack) > 0
    while quill_work:
        quill_lo, quill_hi = quill_stack.pop()
        quill_best = quill_lo
        quill_bestd = 0.0
        quill_i = quill_lo + 1
        while quill_i < quill_hi:
            quill_d = _quill_perp(quill_pts[quill_lo], quill_pts[quill_hi], quill_pts[quill_i])
            quill_newbest = quill_d > quill_bestd
            quill_best = quill_i if quill_newbest else quill_best
            quill_bestd = quill_d if quill_newbest else quill_bestd
            quill_i += 1
        quill_split = quill_bestd > quill_tol
        if quill_split:
            quill_keep[quill_best] = True
            quill_stack.append((quill_lo, quill_best))
            quill_stack.append((quill_best, quill_hi))
        quill_work = len(quill_stack) > 0
    quill_out = [quill_pts[quill_j] for quill_j in range(quill_n) if quill_keep[quill_j]]
    return quill_out


def _quill_split_antimeridian(quill_line):
    quill_out = []
    quill_cur = [quill_line[0]]
    quill_i = 1
    while quill_i < len(quill_line):
        quill_prev = quill_line[quill_i - 1]
        quill_pt = quill_line[quill_i]
        quill_jump = abs(quill_pt[0] - quill_prev[0]) > 180.0
        if quill_jump:
            quill_out.append(quill_cur)
            quill_cur = [quill_pt]
        if quill_jump is False:
            quill_cur.append(quill_pt)
        quill_i += 1
    quill_out.append(quill_cur)
    return quill_out


def _quill_fetch_lines(quill_url):
    quill_req = urllib.request.Request(quill_url, headers={"User-Agent": "makefun-entry2d/1.0"})
    quill_resp = urllib.request.urlopen(quill_req, timeout=60)
    quill_raw = quill_resp.read()
    quill_resp.close()
    quill_doc = json.loads(quill_raw.decode("utf-8"))
    quill_lines = []
    for quill_feat in quill_doc["features"]:
        quill_geom = quill_feat["geometry"]
        quill_kind = quill_geom["type"]
        quill_coords = quill_geom["coordinates"]
        if quill_kind == "LineString":
            quill_lines.append([tuple(quill_p) for quill_p in quill_coords])
        if quill_kind == "MultiLineString":
            for quill_part in quill_coords:
                quill_lines.append([tuple(quill_p) for quill_p in quill_part])
    return quill_lines


def _quill_pack(quill_polys):
    quill_buf = bytearray()
    quill_buf += b"COAST1"
    quill_buf += struct.pack(">I", len(quill_polys))
    for quill_poly in quill_polys:
        quill_buf += struct.pack(">I", len(quill_poly))
        for quill_lon, quill_lat in quill_poly:
            quill_buf += struct.pack(">ff", quill_lon, quill_lat)
    quill_blob = zlib.compress(bytes(quill_buf), 9)
    return quill_blob


def main():
    quill_url = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_coastline.geojson"
    quill_lines = _quill_fetch_lines(quill_url)
    quill_polys = []
    for quill_line in quill_lines:
        for quill_piece in _quill_split_antimeridian(quill_line):
            quill_simple = _quill_simplify(quill_piece, 0.35)
            quill_ok = len(quill_simple) >= 2
            if quill_ok:
                quill_polys.append(quill_simple)
    quill_blob = _quill_pack(quill_polys)
    quill_here = os.path.dirname(os.path.abspath(__file__))
    quill_path = os.path.join(quill_here, "coast.bin")
    quill_f = open(quill_path, "wb")
    quill_f.write(quill_blob)
    quill_f.close()
    quill_total = sum(len(quill_p) for quill_p in quill_polys)
    print("coast.bin: %d polygons, %d points, %d bytes" % (len(quill_polys), quill_total, len(quill_blob)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
