from mindcanvas.cli import build_parser\n\n
def test_parser_smoke():\n    p = build_parser()\n    assert p is not None
