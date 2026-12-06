import hashlib
import os

import render_core as core
import render_map as quillmap
import render_zones as zones


def quill_render(quill_here):
    quill_img, quill_draw = core.quill_new_canvas()
    quill_y = zones.quill_masthead(quill_draw)
    quill_y = zones.quill_kpi_strip(quill_draw, quill_y)
    quill_y = zones.quill_hero_row(quill_draw, quill_y)
    quill_y = zones.quill_why(quill_draw, quill_y + 6)
    quill_y = zones.quill_mid_grid(quill_draw, quill_y + 6)
    quill_map_y = quill_y + 6
    quill_coast = os.path.join(quill_here, "coast.bin")
    quillmap.quill_world_map(quill_draw, [14, quill_map_y, 654, quill_map_y + 170], quill_coast)
    quillmap.quill_region_chart(quill_draw, [664, quill_map_y, 1010, quill_map_y + 170])
    quill_tl = quillmap.quill_timeline(quill_draw, quill_map_y + 176)
    quill_b = zones.quill_briefs(quill_draw, quill_tl + 4)
    zones.quill_datecheck(quill_draw, 980)
    quill_out = os.path.join(quill_here, "entry.png")
    core.quill_save(quill_img, quill_out)
    quill_blob = open(quill_out, "rb").read()
    quill_sha = hashlib.sha256(quill_blob).hexdigest()
    print("entry.png: %d bytes sha256 %s" % (len(quill_blob), quill_sha))
    return quill_out


def main():
    quill_here = os.path.dirname(os.path.abspath(__file__))
    quill_out = quill_render(quill_here)
    quill_done = os.path.isfile(quill_out)
    quill_code = 0 if quill_done else 1
    return quill_code


if __name__ == "__main__":
    raise SystemExit(main())
