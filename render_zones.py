import data
import render_core as core


def quill_masthead(quill_draw):
    quill_title_font = core.quill_font(core.QUILL_SERIF_BOLD, 44)
    quill_sub_font = core.quill_font(core.QUILL_SANS_BOLD, 13)
    quill_tw = quill_draw.textlength(data.QUILL_MASTHEAD, font=quill_title_font)
    quill_tx = int((core.QUILL_W - quill_tw) / 2)
    quill_draw.text((quill_tx, 14), data.QUILL_MASTHEAD, font=quill_title_font, fill=core.QUILL_INK)
    quill_sw = quill_draw.textlength(data.QUILL_SUBHEAD, font=quill_sub_font)
    quill_sx = int((core.QUILL_W - quill_sw) / 2)
    quill_draw.text((quill_sx, 62), data.QUILL_SUBHEAD, font=quill_sub_font, fill=core.QUILL_RED)
    core.quill_rule(quill_draw, 14, 88, 996, core.QUILL_RED, 3)
    return 92


def quill_kpi_strip(quill_draw, quill_y):
    quill_val_font = core.quill_font(core.QUILL_SERIF_BOLD, 20)
    quill_lab_font = core.quill_font(core.QUILL_SANS_BOLD, 9)
    quill_cell_w = 166
    quill_idx = 0
    for quill_value, quill_sup, quill_label in data.QUILL_KPIS:
        quill_x = 14 + quill_idx * quill_cell_w
        quill_draw.text((quill_x, quill_y), quill_value, font=quill_val_font, fill=core.QUILL_INK)
        quill_vw = quill_draw.textlength(quill_value, font=quill_val_font)
        quill_sup_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
        quill_draw.text((quill_x + quill_vw + 2, quill_y), quill_sup, font=quill_sup_font, fill=core.QUILL_RED)
        quill_draw.text((quill_x, quill_y + 24), quill_label, font=quill_lab_font, fill=core.QUILL_MUTED)
        quill_sep = quill_idx > 0
        if quill_sep:
            quill_draw.line([(quill_x - 5, quill_y + 2), (quill_x - 5, quill_y + 32)], fill=core.QUILL_LINE, width=1)
        quill_idx += 1
    core.quill_rule(quill_draw, 14, quill_y + 38, 996, core.QUILL_INK, 1)
    return quill_y + 42


def quill_hero_chart(quill_draw, quill_x, quill_y, quill_w):
    quill_lab_font = core.quill_font(core.QUILL_SANS_BOLD, 11)
    quill_small_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_draw.text((quill_x, quill_y), "DEATH TOLL: 26", font=quill_lab_font, fill=core.QUILL_RED)
    quill_bar_y = quill_y + 16
    quill_scene_w = int(quill_w * 22 / 26)
    quill_draw.rectangle([quill_x, quill_bar_y, quill_x + quill_scene_w, quill_bar_y + 14], fill=core.QUILL_RED)
    quill_draw.rectangle([quill_x + quill_scene_w, quill_bar_y, quill_x + quill_w, quill_bar_y + 14], fill=core.QUILL_GOLD)
    quill_draw.text((quill_x + 6, quill_bar_y + 2), "22 AT SCENE", font=quill_small_font, fill=(255, 255, 255))
    quill_hosp = "4 DIED IN HOSPITAL"
    quill_hw = quill_draw.textlength(quill_hosp, font=quill_small_font)
    quill_draw.text((quill_x + quill_w - quill_hw, quill_bar_y + 18), quill_hosp, font=quill_small_font, fill=core.QUILL_INK)
    return quill_bar_y + 34


def quill_hero_card(quill_draw, quill_hero, quill_box):
    quill_x, quill_y, quill_x2, quill_y2 = quill_box
    core.quill_card(quill_draw, quill_box, core.QUILL_CARD, core.QUILL_INK)
    quill_ix = quill_x + 10
    quill_iw = quill_x2 - quill_x - 20
    quill_num_font = core.quill_font(core.QUILL_SERIF_BOLD, 22)
    quill_draw.text((quill_ix, quill_y + 8), str(quill_hero["n"]), font=quill_num_font, fill=core.QUILL_RED)
    quill_tag_end = core.quill_tag(quill_draw, quill_ix + 30, quill_y + 10, quill_hero["tag"], core.QUILL_NAVY)
    quill_title_font = core.quill_font(core.QUILL_SERIF_BOLD, 24)
    quill_title_lines = core.quill_wrap(quill_draw, quill_hero["title"], quill_title_font, quill_iw)
    quill_ty = quill_y + 34
    quill_after_title = core.quill_draw_lines(quill_draw, quill_title_lines, quill_ix, quill_ty, quill_title_font, core.QUILL_INK, 29)
    quill_body_font = core.quill_font(core.QUILL_SANS, 12)
    quill_body_lines = core.quill_wrap(quill_draw, quill_hero["body"], quill_body_font, quill_iw)
    quill_by = quill_after_title + 4
    quill_after_body = core.quill_draw_lines(quill_draw, quill_body_lines, quill_ix, quill_by, quill_body_font, core.QUILL_INK, 15)
    quill_chart_hero = quill_hero["n"] == 1
    quill_cy = quill_after_body + 6
    if quill_chart_hero:
        quill_cy = quill_hero_chart(quill_draw, quill_ix, quill_cy, quill_iw)
    quill_src_font = core.quill_font(core.QUILL_SANS, 10)
    quill_src = "Source: " + quill_hero["source"]
    quill_sw = quill_draw.textlength(quill_src, font=quill_src_font)
    quill_draw.text((quill_x2 - 10 - quill_sw, quill_y2 - 22), quill_src, font=quill_src_font, fill=core.QUILL_MUTED)
    return quill_cy


def quill_hero_row(quill_draw, quill_y):
    quill_widths = [325, 326, 325]
    quill_x = 14
    quill_i = 0
    for quill_hero in data.QUILL_HEROES:
        quill_w = quill_widths[quill_i]
        quill_hero_card(quill_draw, quill_hero, [quill_x, quill_y, quill_x + quill_w, quill_y + 200])
        quill_x += quill_w + 10
        quill_i += 1
    return quill_y + 200


def quill_why(quill_draw, quill_y):
    quill_box = [14, quill_y, 1010, quill_y + 30]
    quill_draw.rectangle(quill_box, fill=(255, 248, 220), outline=core.QUILL_GOLD, width=1)
    quill_draw.rectangle([14, quill_y, 20, quill_y + 30], fill=core.QUILL_RED)
    quill_font_obj = core.quill_font(core.QUILL_SANS, 11)
    quill_lines = core.quill_wrap(quill_draw, data.QUILL_WHY, quill_font_obj, 960)
    quill_draw.text((28, quill_y + 3), quill_lines[0], font=quill_font_obj, fill=core.QUILL_INK)
    quill_second = len(quill_lines) > 1
    if quill_second:
        quill_draw.text((28, quill_y + 17), quill_lines[1], font=quill_font_obj, fill=core.QUILL_INK)
    return quill_y + 30


def quill_mid_card(quill_draw, quill_mid, quill_box):
    quill_x, quill_y, quill_x2, quill_y2 = quill_box
    core.quill_card(quill_draw, quill_box, core.QUILL_CARD, core.QUILL_LINE)
    quill_ix = quill_x + 8
    quill_iw = quill_x2 - quill_x - 16
    quill_head_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_head = "%d \u00b7 %s" % (quill_mid["n"], quill_mid["tag"])
    quill_draw.text((quill_ix, quill_y + 6), quill_head, font=quill_head_font, fill=core.QUILL_RED)
    quill_title_font = core.quill_font(core.QUILL_SERIF_BOLD, 14)
    quill_title_lines = core.quill_wrap(quill_draw, quill_mid["title"], quill_title_font, quill_iw)
    quill_after_title = core.quill_draw_lines(quill_draw, quill_title_lines, quill_ix, quill_y + 22, quill_title_font, core.QUILL_INK, 17)
    quill_body_font = core.quill_font(core.QUILL_SANS, 11)
    quill_body_lines = core.quill_wrap(quill_draw, quill_mid["body"], quill_body_font, quill_iw)
    quill_after_body = core.quill_draw_lines(quill_draw, quill_body_lines, quill_ix, quill_after_title + 3, quill_body_font, core.QUILL_INK, 14)
    quill_src_font = core.quill_font(core.QUILL_SANS, 9)
    quill_src = "Source: " + quill_mid["source"]
    quill_sw = quill_draw.textlength(quill_src, font=quill_src_font)
    quill_draw.text((quill_x2 - 8 - quill_sw, quill_y2 - 16), quill_src, font=quill_src_font, fill=core.QUILL_MUTED)
    return quill_after_body


def quill_mid_grid(quill_draw, quill_y):
    quill_widths = [241, 242, 241, 242]
    quill_row_h = 116
    quill_row = 0
    for quill_r in range(2):
        quill_x = 14
        quill_c = 0
        for quill_mid in data.QUILL_MIDS[quill_r * 4:(quill_r + 1) * 4]:
            quill_w = quill_widths[quill_c]
            quill_mid_card(quill_draw, quill_mid, [quill_x, quill_y + quill_row, quill_x + quill_w, quill_y + quill_row + quill_row_h])
            quill_x += quill_w + 10
            quill_c += 1
        quill_row += quill_row_h + 8
    return quill_y + quill_row - 8


def quill_briefs(quill_draw, quill_y):
    quill_head_font = core.quill_font(core.QUILL_SANS_BOLD, 10)
    quill_draw.text((14, quill_y), "THE REST OF THE DAY \u2014 BRIEFS", font=quill_head_font, fill=core.QUILL_INK)
    core.quill_rule(quill_draw, 14, quill_y + 14, 996, core.QUILL_LINE, 1)
    quill_font_obj = core.quill_font(core.QUILL_SANS, 10)
    quill_col_w = 488
    quill_row = 0
    for quill_idx in range(9):
        quill_ry = quill_y + 18 + quill_row * 11
        for quill_col in range(2):
            quill_n, quill_title, quill_src = data.QUILL_BRIEFS[quill_idx + quill_col * 9]
            quill_text = "%d \u00b7 %s \u2014 %s" % (quill_n, quill_title, quill_src)
            core.quill_assert_fits(quill_draw, quill_text, quill_font_obj, quill_col_w, "brief %d" % quill_n)
            quill_cx = 14 + quill_col * (quill_col_w + 20)
            quill_draw.text((quill_cx, quill_ry), quill_text, font=quill_font_obj, fill=core.QUILL_INK)
        quill_row += 1
    return quill_y + 18 + 9 * 11


def quill_datecheck(quill_draw, quill_y):
    quill_box = [14, quill_y, 1010, quill_y + 40]
    quill_draw.rectangle(quill_box, fill=core.QUILL_NAVY)
    quill_lab_font = core.quill_font(core.QUILL_SANS_BOLD, 11)
    quill_lab = "DATE CHECK \u2014 4 DECEMBER, NOT TODAY:  "
    quill_draw.text((22, quill_y + 13), quill_lab, font=quill_lab_font, fill=(255, 255, 255))
    quill_lw = quill_draw.textlength(quill_lab, font=quill_lab_font)
    quill_item_font = core.quill_font(core.QUILL_SANS, 11)
    quill_items = " \u00b7 ".join(data.QUILL_DATECHECK)
    quill_draw.text((22 + quill_lw, quill_y + 13), quill_items, font=quill_item_font, fill=core.QUILL_GOLD)
    return quill_y + 40
