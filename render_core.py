import os

from PIL import Image, ImageDraw, ImageFont

QUILL_W = 1024
QUILL_H = 1024
QUILL_MARGIN = 14

QUILL_PAPER = (250, 246, 235)
QUILL_INK = (16, 24, 48)
QUILL_RED = (178, 34, 34)
QUILL_TEAL = (13, 102, 102)
QUILL_GOLD = (198, 148, 38)
QUILL_CARD = (255, 253, 247)
QUILL_LINE = (120, 116, 104)
QUILL_MUTED = (74, 78, 92)
QUILL_NAVY = (22, 34, 68)

QUILL_FONT_DIR = "/usr/share/fonts/truetype/liberation"
QUILL_SERIF_BOLD = os.path.join(QUILL_FONT_DIR, "LiberationSerif-Bold.ttf")
QUILL_SERIF = os.path.join(QUILL_FONT_DIR, "LiberationSerif-Regular.ttf")
QUILL_SANS_BOLD = os.path.join(QUILL_FONT_DIR, "LiberationSans-Bold.ttf")
QUILL_SANS = os.path.join(QUILL_FONT_DIR, "LiberationSans-Regular.ttf")

QUILL_FONT_CACHE = {}


def quill_font(quill_path, quill_size):
    quill_key = (quill_path, quill_size)
    quill_hit = quill_key in QUILL_FONT_CACHE
    if quill_hit is False:
        QUILL_FONT_CACHE[quill_key] = ImageFont.truetype(quill_path, quill_size)
    quill_font_obj = QUILL_FONT_CACHE[quill_key]
    return quill_font_obj


def quill_new_canvas():
    quill_img = Image.new("RGB", (QUILL_W, QUILL_H), QUILL_PAPER)
    quill_draw = ImageDraw.Draw(quill_img)
    return quill_img, quill_draw


def quill_wrap(quill_draw, quill_text, quill_font_obj, quill_max_w):
    quill_words = quill_text.split(" ")
    quill_lines = []
    quill_cur = ""
    for quill_word in quill_words:
        quill_trial = quill_word if quill_cur == "" else quill_cur + " " + quill_word
        quill_wide = quill_draw.textlength(quill_trial, font=quill_font_obj) > quill_max_w
        if quill_wide:
            quill_lines.append(quill_cur)
            quill_cur = quill_word
        if quill_wide is False:
            quill_cur = quill_trial
    if quill_cur != "":
        quill_lines.append(quill_cur)
    return quill_lines


def quill_text_fits(quill_draw, quill_text, quill_font_obj, quill_max_w):
    quill_wide = quill_draw.textlength(quill_text, font=quill_font_obj) > quill_max_w
    quill_fits = quill_wide is False
    return quill_fits


def quill_draw_lines(quill_draw, quill_lines, quill_x, quill_y, quill_font_obj, quill_fill, quill_leading):
    quill_cursor = quill_y
    for quill_line in quill_lines:
        quill_draw.text((quill_x, quill_cursor), quill_line, font=quill_font_obj, fill=quill_fill)
        quill_cursor += quill_leading
    return quill_cursor


def quill_assert_fits(quill_draw, quill_text, quill_font_obj, quill_max_w, quill_label):
    quill_ok = quill_text_fits(quill_draw, quill_text, quill_font_obj, quill_max_w)
    if quill_ok is False:
        raise ValueError("overflow %s: %r" % (quill_label, quill_text))
    return quill_ok


def quill_card(quill_draw, quill_box, quill_fill, quill_outline):
    quill_draw.rounded_rectangle(quill_box, radius=6, fill=quill_fill, outline=quill_outline, width=1)
    return quill_box


def quill_tag(quill_draw, quill_x, quill_y, quill_text, quill_fill):
    quill_font_obj = quill_font(QUILL_SANS_BOLD, 10)
    quill_tw = quill_draw.textlength(quill_text, font=quill_font_obj)
    quill_pad = 6
    quill_box = [quill_x, quill_y, quill_x + int(quill_tw) + quill_pad * 2, quill_y + 16]
    quill_draw.rounded_rectangle(quill_box, radius=3, fill=quill_fill)
    quill_draw.text((quill_x + quill_pad, quill_y + 2), quill_text, font=quill_font_obj, fill=(255, 255, 255))
    return quill_box[2]


def quill_rule(quill_draw, quill_x, quill_y, quill_w, quill_fill, quill_h):
    quill_draw.rectangle([quill_x, quill_y, quill_x + quill_w, quill_y + quill_h], fill=quill_fill)
    return quill_y + quill_h


def quill_luma(quill_rgb):
    quill_value = 0.2126 * quill_rgb[0] + 0.7152 * quill_rgb[1] + 0.0722 * quill_rgb[2]
    return quill_value


def quill_contrast(quill_a, quill_b):
    quill_la = quill_luma(quill_a) / 255.0
    quill_lb = quill_luma(quill_b) / 255.0
    quill_hi = quill_la if quill_la > quill_lb else quill_lb
    quill_lo = quill_lb if quill_la > quill_lb else quill_la
    quill_ratio = (quill_hi + 0.05) / (quill_lo + 0.05)
    return quill_ratio


def quill_save(quill_img, quill_path):
    quill_img.save(quill_path, format="PNG", optimize=True)
    return quill_path
