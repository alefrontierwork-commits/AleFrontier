import pytest

from control_center_gui import 날짜표시, 금액표시, 정수변환, harness_command, parse_verification_output


def test_korean_display_helpers():
    assert 금액표시(1234567) == "1,234,567원"
    assert 금액표시(None) == "-"
    assert 날짜표시(None) == "-"


def test_integer_parser_accepts_korean_money_format():
    assert 정수변환("1,200,000원", "예상 금액") == 1200000
    assert 정수변환("", "예상 금액") is None
    with pytest.raises(ValueError, match="숫자로 입력"):
        정수변환("백만원", "예상 금액")


def test_harness_command_and_result_parser_use_local_verification_scripts():
    command = harness_command(True)
    assert command[-1].endswith("scripts\\verify.ps1")
    result = parse_verification_output("Harness check passed: 10 required artifacts\n151 passed, 1 skipped", 0)
    assert result["passed"] is True
    assert result["tests_passed"] == 151
    assert result["tests_skipped"] == 1
