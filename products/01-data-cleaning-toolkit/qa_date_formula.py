"""
QA Flag 날짜 검사를 cleaning_script.gs의 normalizeDateDetailed()와 동일하게
동작시키기 위한 순수 스프레드시트 수식(Excel/Sheets 공통 함수만 사용, REGEX 불필요).

실제 워크북 수식과 cleaning_script.gs의 판정 일치는 test_formula_parity.py가
검증한다. 이 모듈은 양쪽 구현이 공유하는 수식을 생성할 뿐, 검증 결과 자체를
주석으로 주장하지 않는다.

ROLES 순서대로 실제 시트 컬럼에 순차 배정한다(문자 이름이 실제 열 문자와
같다고 가정하지 않는다 - col_map으로 매핑).
"""

ROLES = ['text', 'is_date', 'sep1pos', 'sep1char', 'num1str', 'sep2pos', 'sep2char',
         'num2str', 'yearstr', 'shape_valid', 'num1', 'num2', 'yearraw', 'yearnorm',
         'interpA', 'interpB', 'numeric_valid', 'numeric_ambiguous',
         'iso_shape', 'iso_year', 'iso_month', 'iso_day', 'iso_valid',
         'fallback_datevalue', 'date_ok', 'date_review_required']


def formulas_for_row(r, col_map, date_col, convention_cell="'Settings'!$B$3"):
    """col_map: role -> column letter (e.g. {'text': 'L', 'is_date': 'M', ...})."""
    B = f'{date_col}{r}'
    c = {role: f'{col_map[role]}{r}' for role in ROLES}
    f = {}
    f['text'] = f'=TRIM({B})'
    f['is_date'] = f'=ISNUMBER({B})'
    f['sep1pos'] = (f'=IFERROR(MIN(IFERROR(FIND(".",{c["text"]}),9999),'
                     f'IFERROR(FIND("/",{c["text"]}),9999),IFERROR(FIND("-",{c["text"]}),9999)),9999)')
    f['sep1char'] = f'=IF({c["sep1pos"]}=9999,"",MID({c["text"]},{c["sep1pos"]},1))'
    f['num1str'] = f'=IF({c["sep1pos"]}=9999,"",LEFT({c["text"]},{c["sep1pos"]}-1))'
    f['sep2pos'] = (f'=IF({c["sep1pos"]}=9999,9999,IFERROR(MIN('
                     f'IFERROR(FIND(".",{c["text"]},{c["sep1pos"]}+1),9999),'
                     f'IFERROR(FIND("/",{c["text"]},{c["sep1pos"]}+1),9999),'
                     f'IFERROR(FIND("-",{c["text"]},{c["sep1pos"]}+1),9999)),9999))')
    f['sep2char'] = f'=IF({c["sep2pos"]}=9999,"",MID({c["text"]},{c["sep2pos"]},1))'
    f['num2str'] = (f'=IF(OR({c["sep1pos"]}=9999,{c["sep2pos"]}=9999),"",'
                     f'MID({c["text"]},{c["sep1pos"]}+1,{c["sep2pos"]}-{c["sep1pos"]}-1))')
    f['yearstr'] = (f'=IF({c["sep2pos"]}=9999,"",'
                     f'MID({c["text"]},{c["sep2pos"]}+1,LEN({c["text"]})-{c["sep2pos"]}))')
    f['shape_valid'] = (
        f'=IF(AND({c["sep1pos"]}<>9999,{c["sep2pos"]}<>9999,{c["sep1char"]}={c["sep2char"]},'
        f'LEN({c["num1str"]})>=1,LEN({c["num1str"]})<=2,ISNUMBER(VALUE({c["num1str"]})),'
        f'LEN({c["num2str"]})>=1,LEN({c["num2str"]})<=2,ISNUMBER(VALUE({c["num2str"]})),'
        f'LEN({c["yearstr"]})>=2,LEN({c["yearstr"]})<=4,ISNUMBER(VALUE({c["yearstr"]}))),TRUE,FALSE)'
    )
    f['num1'] = f'=IF({c["shape_valid"]},VALUE({c["num1str"]}),"")'
    f['num2'] = f'=IF({c["shape_valid"]},VALUE({c["num2str"]}),"")'
    f['yearraw'] = f'=IF({c["shape_valid"]},VALUE({c["yearstr"]}),"")'
    f['yearnorm'] = f'=IF({c["shape_valid"]},IF({c["yearraw"]}<100,{c["yearraw"]}+2000,{c["yearraw"]}),"")'
    # interpA = MM/DD, interpB = DD/MM. Dot-separated input is always DD.MM;
    # slash/dash input follows the one-time Settings selection. REVIEW accepts
    # a single calendar-valid interpretation but flags two valid, different
    # interpretations instead of guessing.
    f['interpA'] = (f'=IF({c["shape_valid"]},IFERROR(AND('
                     f'YEAR(DATE({c["yearnorm"]},{c["num1"]},{c["num2"]}))={c["yearnorm"]},'
                     f'MONTH(DATE({c["yearnorm"]},{c["num1"]},{c["num2"]}))={c["num1"]},'
                     f'DAY(DATE({c["yearnorm"]},{c["num1"]},{c["num2"]}))={c["num2"]}),FALSE),FALSE)')
    f['interpB'] = (f'=IF({c["shape_valid"]},IFERROR(AND('
                     f'YEAR(DATE({c["yearnorm"]},{c["num2"]},{c["num1"]}))={c["yearnorm"]},'
                     f'MONTH(DATE({c["yearnorm"]},{c["num2"]},{c["num1"]}))={c["num2"]},'
                     f'DAY(DATE({c["yearnorm"]},{c["num2"]},{c["num1"]}))={c["num1"]}),FALSE),FALSE)')
    f['numeric_valid'] = (
        f'=IF({c["shape_valid"]},IF({c["sep1char"]}=".",{c["interpB"]},'
        f'IF({convention_cell}="MM/DD",{c["interpA"]},'
        f'IF({convention_cell}="DD/MM",{c["interpB"]},'
        f'OR({c["interpA"]},{c["interpB"]})))),FALSE)'
    )
    f['numeric_ambiguous'] = (
        f'=IF({c["shape_valid"]},AND({convention_cell}="REVIEW",'
        f'OR({c["sep1char"]}="/",{c["sep1char"]}="-"),'
        f'{c["interpA"]},{c["interpB"]},{c["num1"]}<>{c["num2"]}),FALSE)'
    )
    f['iso_shape'] = (
        f'=IF(AND(LEN({c["text"]})=10,MID({c["text"]},5,1)="-",MID({c["text"]},8,1)="-",'
        f'ISNUMBER(VALUE(LEFT({c["text"]},4))),ISNUMBER(VALUE(MID({c["text"]},6,2))),'
        f'ISNUMBER(VALUE(MID({c["text"]},9,2)))),TRUE,FALSE)'
    )
    f['iso_year'] = f'=IF({c["iso_shape"]},VALUE(LEFT({c["text"]},4)),"")'
    f['iso_month'] = f'=IF({c["iso_shape"]},VALUE(MID({c["text"]},6,2)),"")'
    f['iso_day'] = f'=IF({c["iso_shape"]},VALUE(MID({c["text"]},9,2)),"")'
    f['iso_valid'] = (f'=IF({c["iso_shape"]},IFERROR(AND('
                       f'YEAR(DATE({c["iso_year"]},{c["iso_month"]},{c["iso_day"]}))={c["iso_year"]},'
                       f'MONTH(DATE({c["iso_year"]},{c["iso_month"]},{c["iso_day"]}))={c["iso_month"]},'
                       f'DAY(DATE({c["iso_year"]},{c["iso_month"]},{c["iso_day"]}))={c["iso_day"]}),FALSE),FALSE)')
    f['fallback_datevalue'] = (f'=IF(OR({c["iso_shape"]},{c["shape_valid"]}),FALSE,'
                                f'IFERROR(ISNUMBER(DATEVALUE({c["text"]})),FALSE))')
    f['date_ok'] = (f'=OR({c["is_date"]},AND({c["iso_shape"]},{c["iso_valid"]}),'
                     f'AND({c["shape_valid"]},{c["numeric_valid"]}),{c["fallback_datevalue"]})')
    f['date_review_required'] = f'=OR(NOT({c["date_ok"]}),{c["numeric_ambiguous"]})'
    return f
