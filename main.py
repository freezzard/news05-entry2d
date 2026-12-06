import os


def _quill_source_path():
    quill_here = os.path.dirname(os.path.abspath(__file__))
    quill_source = os.path.join(quill_here, "entry.png")
    return quill_source


def _quill_target_path():
    quill_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    quill_base = quill_env or "/output"
    quill_here = os.path.dirname(os.path.abspath(__file__))
    quill_picked = quill_base if os.path.isdir(quill_base) else quill_here
    quill_target = os.path.join(quill_picked, "entry.png")
    return quill_target


def _quill_copy_bytes(quill_source, quill_target):
    quill_reader = open(quill_source, "rb")
    quill_payload = quill_reader.read()
    quill_reader.close()
    quill_writer = open(quill_target, "wb")
    quill_writer.write(quill_payload)
    quill_writer.close()
    return len(quill_payload)


def main():
    quill_source = _quill_source_path()
    quill_target = _quill_target_path()
    quill_written = _quill_copy_bytes(quill_source, quill_target)
    print("wrote %d bytes to %s" % (quill_written, quill_target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
