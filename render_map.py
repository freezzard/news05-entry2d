import os
import struct
import zlib

import data
import render_core as core

QUILL_PIN_SHIFT = {4: (-14, 12), 5: (16, -12), 11: (26, 14)}


def quill_load_coast(quill_path):
    quill_raw = open(quill_path, "rb").read()
    quill_blob = zlib.decompress(quill_raw)
    quill_magic = quill_blob[:6]
    quill_ok = quill_magic == b"COAST1"
    if quill_ok is False:
        raise ValueError("bad coast magic")
    quill_count = struct.unpack(">I", quill_blob[6:10])[0]
    quill_off = 10
    quill_polys = []
    for quill_p in range(quill_count):
        quill_n = struct.unpack(">I", quill_blob[quill_off:quill_off + 4])[0]
        quill_off += 4
        quill_poly = []
        for quill_j in range(quill_n):
            quill_lon, quill_lat = struct.unpack(">ff", quill_blob[quill_off:quill_off + 8])
            quill_off += 8
            quill_poly.append((quill_lon, quill_lat))
        quill_polys.append(quill_poly)
    return quill_polys


def quill_project(quill_lon, quill_lat, quill_box):
    quill_x0, quill_y0, quill_x1, quill_y1 = quill_box
    quill_fx = (quill_lon + 180.0) / 360.0
    quill_fy = (90.0 - quill_lat) / 180.0
    quill_px = quill_x0 + quill_fx * (quill_x1 - quill_x0)
    quill_py = quill_y0 + quill_fy * (quill_y1 - quill_y0)
    return quill_px, quill_py


def quill_world_map(quill_draw, quill_box, quill_coast_path):
    quill_x0, quill_y0, quill_x1, quill_y1 = quill_box
    quill_draw.rectangle(quill_box, fill=core.QUILL_NAVY, outline=core.QUILL_GOLD, width=1)
    quill_title_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_draw.text((quill_x0 + 8, quill_y0 + 6), "WORLD MAP \u2014 11 PINNED STORIES", font=quill_title_font, fill=core.QUILL_GOLD)
    quill_map_box = [quill_x0 + 6, quill_y0 + 22, quill_x1 - 6, quill_y1 - 6]
    quill_polys = quill_load_coast(quill_coast_path)
    quill_coast_col = (178, 196, 214)
    for quill_poly in quill_polys:
        quill_pts = [quill_project(quill_lon, quill_lat, quill_map_box) for quill_lon, quill_lat in quill_poly]
        quill_draw.line(quill_pts, fill=quill_coast_col, width=1)
    quill_pin_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_pins = data.QUILL_HEROES + data.QUILL_MIDS
    for quill_story in quill_pins:
        quill_lon, quill_lat = quill_story["pin"]
        quill_px, quill_py = quill_project(quill_lon, quill_lat, quill_map_box)
        quill_shift = QUILL_PIN_SHIFT.get(quill_story["n"], (0, 0))
        quill_ox = quill_px + quill_shift[0]
        quill_oy = quill_py + quill_shift[1]
        quill_shifted = quill_shift != (0, 0)
        if quill_shifted:
            quill_draw.line([(quill_px, quill_py), (quill_ox, quill_oy)], fill=core.QUILL_GOLD, width=1)
        quill_r = 9
        quill_draw.ellipse([quill_ox - quill_r, quill_oy - quill_r, quill_ox + quill_r, quill_oy + quill_r], fill=core.QUILL_RED, outline=(255, 255, 255), width=1)
        quill_num = str(quill_story["n"])
        quill_nw = quill_draw.textlength(quill_num, font=quill_pin_font)
        quill_draw.text((quill_ox - quill_nw / 2, quill_oy - 6), quill_num, font=quill_pin_font, fill=(255, 255, 255))
    return quill_box


def quill_region_chart(quill_draw, quill_box):
    quill_x0, quill_y0, quill_x1, quill_y1 = quill_box
    core.quill_card(quill_draw, quill_box, core.QUILL_CARD, core.QUILL_LINE)
    quill_title_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_draw.text((quill_x0 + 10, quill_y0 + 8), "STORIES BY REGION \u2014 29 TOTAL", font=quill_title_font, fill=core.QUILL_INK)
    quill_lab_font = core.quill_font(core.QUILL_SANS_BOLD, 11)
    quill_val_font = core.quill_font(core.QUILL_SANS_BOLD, 12)
    quill_ry = quill_y0 + 32
    quill_bar_x = quill_x0 + 118
    quill_bar_max = quill_x1 - quill_bar_x - 40
    for quill_name, quill_count in data.QUILL_REGIONS:
        quill_draw.text((quill_x0 + 10, quill_ry), quill_name, font=quill_lab_font, fill=core.QUILL_INK)
        quill_bw = int(quill_bar_max * quill_count / 10)
        quill_draw.rectangle([quill_bar_x, quill_ry + 1, quill_bar_x + quill_bw, quill_ry + 13], fill=core.QUILL_TEAL)
        quill_draw.text((quill_bar_x + quill_bw + 6, quill_ry), str(quill_count), font=quill_val_font, fill=core.QUILL_INK)
        quill_ry += 26
    return quill_box


def quill_timeline(quill_draw, quill_y):
    quill_title_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_draw.text((14, quill_y), "24 HOURS IN UTC", font=quill_title_font, fill=core.QUILL_INK)
    quill_line_y = quill_y + 22
    quill_draw.line([(14, quill_line_y), (1010, quill_line_y)], fill=core.QUILL_INK, width=2)
    quill_tick_font = core.quill_font(core.QUILL_SANS, 9)
    for quill_h in [0, 6, 12, 18, 24]:
        quill_tx = 14 + int(996 * quill_h / 24)
        quill_draw.line([(quill_tx, quill_line_y - 3), (quill_tx, quill_line_y + 3)], fill=core.QUILL_INK, width=1)
        quill_tlab = "%02d:00" % quill_h
        quill_tlw = quill_draw.textlength(quill_tlab, font=quill_tick_font)
        quill_tlx = quill_tx - quill_tlw / 2
        quill_tlx = 14 if quill_tlx < 14 else quill_tlx
        quill_tlx = 1010 - quill_tlw if quill_tlx + quill_tlw > 1010 else quill_tlx
        quill_draw.text((quill_tlx, quill_line_y + 6), quill_tlab, font=quill_tick_font, fill=core.QUILL_MUTED)
    quill_lab_font = core.quill_font(core.QUILL_SANS_BOLD, 9)
    quill_i = 0
    for quill_hour, quill_label in data.QUILL_TIMELINE:
        quill_mx = 14 + int(996 * quill_hour / 24)
        quill_draw.ellipse([quill_mx - 4, quill_line_y - 4, quill_mx + 4, quill_line_y + 4], fill=core.QUILL_RED, outline=(255, 255, 255), width=1)
        quill_lw = quill_draw.textlength(quill_label, font=quill_lab_font)
        quill_lx = quill_mx - quill_lw / 2
        quill_lx = 14 if quill_lx < 14 else quill_lx
        quill_lx = 1010 - quill_lw if quill_lx + quill_lw > 1010 else quill_lx
        quill_above = quill_i % 2 == 0
        quill_ly = quill_line_y - 16 if quill_above else quill_line_y + 16
        quill_draw.text((quill_lx, quill_ly), quill_label, font=quill_lab_font, fill=core.QUILL_INK)
        quill_i += 1
    return quill_line_y + 34
