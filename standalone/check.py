"""Offline checks for each ordering of a built-in and an external display."""


def verify_layout(c, layout):
    dest = layout["selected"]
    from touchink_plugin import drawing_screen
    assert drawing_screen(layout)["id"] == dest
    import dptouch_ink_text as text
    assert text.binary().is_file()
