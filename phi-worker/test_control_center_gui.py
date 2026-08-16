import pytest

from control_center_gui import 날짜표시, 금액표시, 정수변환


def test_korean_display_helpers():
    assert 금액표시(1234567) == "1,234,567원"
    assert 금액표시(None) == "-"
    assert 날짜표시(None) == "-"


def test_integer_parser_accepts_korean_money_format():
    assert 정수변환("1,200,000원", "예상 금액") == 1200000
    assert 정수변환("", "예상 금액") is None
    with pytest.raises(ValueError, match="숫자로 입력"):
        정수변환("백만원", "예상 금액")
