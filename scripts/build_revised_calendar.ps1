$ErrorActionPreference = 'Stop'

function Escape-Ics([string]$Text) {
    $Text.Replace('\\', '\\\\').Replace(';', '\;').Replace(',', '\,').Replace("`r`n", '\n').Replace("`n", '\n')
}

function Add-Event([System.Collections.Generic.List[string]]$Lines, [string]$Uid, [datetime]$Date, [string]$Summary, [string]$Description, [string]$Rrule = '') {
    $Lines.Add('BEGIN:VEVENT')
    $Lines.Add("UID:$Uid")
    $Lines.Add('DTSTAMP:20260827T000000Z')
    $Lines.Add('DTSTART;VALUE=DATE:' + $Date.ToString('yyyyMMdd'))
    $Lines.Add('DTEND;VALUE=DATE:' + $Date.AddDays(1).ToString('yyyyMMdd'))
    if ($Rrule) { $Lines.Add("RRULE:$Rrule") }
    $Lines.Add('SUMMARY:' + (Escape-Ics $Summary))
    $Lines.Add('DESCRIPTION:' + (Escape-Ics $Description))
    $Lines.Add('END:VEVENT')
}

function Get-HackCode([string]$Task) {
    $codes = @()
    if ($Task -match 'OpenCV') { $codes += 'A-1' }
    if ($Task -match '원티드') { $codes += 'A-2' }
    if ($Task -match 'Apertus') { $codes += 'A-3' }
    if ($Task -match '메이플') { $codes += 'A-4' }
    if ($Task -match 'AI Solution') { $codes += 'A-5' }
    if ($Task -match 'SustainableFinance') { $codes += 'A-6' }
    if ($codes.Count -eq 1) { return $codes[0] }
    return 'A'
}

function Get-ProjectName([string]$Code) {
    switch ($Code) {
        'A' { '일반 참가 해커톤 통합 운영' }
        'A-1' { 'OpenCV AI Competition 2026' }
        'A-2' { 'Wanted AI Championship 2026' }
        'A-3' { 'Hack Apertus' }
        'A-4' { 'MapleStory Worlds 글로벌 개발 콘테스트' }
        'A-5' { 'AI Solution Makers' }
        'A-6' { 'SustainableFinance.Live' }
        'B' { '20개 고유 판매 오퍼 카탈로그 설계' }
        'B-1' { '13개 판매 채널 계정·KYC·정산 준비' }
        'B-2' { 'Excel/CSV Data Cleaning Toolkit' }
        'B-3' { 'Budget & Expense Tracker Dashboard' }
        'B-4' { 'Ecommerce Order, Inventory & Reconciliation Dashboard' }
        'B-5' { 'AI Automation Starter Pack' }
        'B-6' { '해외 Gig 10개 채널 리스팅 제작' }
        'B-7' { '전체 판매 채널 출시 승인' }
        'B-8' { '해외 Gig 채널 판매 개시' }
        'C-1' { '크몽 블로그 연계 판매' }
        'C-2' { 'Gumroad 블로그 연계 판매' }
        'C-3' { '오투잡 블로그 연계 판매' }
        'D' { 'GitHub 포트폴리오 구조 설계' }
        'D-1' { '데이터 클렌징 제품 포트폴리오' }
        'D-2' { '예산·지출 제품 포트폴리오' }
        'D-3' { '이커머스 데이터 제품 포트폴리오' }
        'D-4' { 'AI 자동화 제품 포트폴리오' }
        'D-5' { '판매 상품·데이터 직무 통합 포트폴리오' }
        'D-6' { 'GitHub 주간 유지관리' }
        'D-7' { 'GitHub 월간 콘텐츠 갱신' }
        'D-8' { 'GitHub 분기 포트폴리오 검토' }
        default { throw "Unknown project code: $Code" }
    }
}

function Get-HackDeliverable([string]$Task) {
    if ($Task -match '지원|신청|등록') { return '참가 자격 재확인 기록, 제출한 신청서 사본 또는 접수 확인 화면' }
    if ($Task -match '제출|마감|출품') { return '최종 제출 링크, 제출 시각, 접수 확인 화면, 제출 파일 체크섬' }
    if ($Task -match '테스트|검증|측정|평가') { return '실행 명령, 테스트 또는 측정 결과, 실패 사례와 수정 내역' }
    if ($Task -match '영상|README|문서|보고서|다이어그램') { return '검토 가능한 문서·영상·다이어그램 파일과 깨지지 않는 공개 링크' }
    if ($Task -match '구현|개발|기능|파이프라인|배포') { return '실행 가능한 코드 또는 데모, 최소 테스트, 현재 한계가 적힌 작업 기록' }
    if ($Task -match '주제|문제|설계|구조|범위|트랙') { return '문제 정의, 대상 사용자, 성공 지표, 범위 밖 항목이 포함된 1페이지 결정 기록' }
    return '당일 작업 결과, 결정 사항, 다음 작업 입력값이 남은 진행 기록'
}

$lines = [System.Collections.Generic.List[string]]::new()
$lines.AddRange([string[]]@('BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//AleFrontier//Revised Plan//KO', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH'))

# Preserve every general-public hackathon task, moving Sunday work to Saturday.
$source = Get-Content -Raw -Encoding utf8 "$PSScriptRoot\..\hackathon_daily_plan_2026.ics"
$matches = [regex]::Matches($source, 'DTSTART;VALUE=DATE:(?<date>\d{8})[\s\S]*?SUMMARY:(?<summary>[^\r\n]+)')
$index = 0
foreach ($match in $matches) {
    $date = [datetime]::ParseExact($match.Groups['date'].Value, 'yyyyMMdd', $null)
    if ($date -lt [datetime]'2026-08-28') { continue }
    if ($date.DayOfWeek -eq 'Sunday') { $date = $date.AddDays(-1) }
    $index++
    $task = $match.Groups['summary'].Value
    $code = Get-HackCode $task
    $description = "프로젝트명: $(Get-ProjectName $code)`n프로젝트 코드: $code`n분류: 일반 참가 가능 해커톤`n세부 작업: $task`n할 일: 일정에 적힌 범위를 실제 산출물로 완료하고 관련 링크와 결정 사항을 작업 기록에 남긴다.`n산출물: $(Get-HackDeliverable $task)`n완료 조건: 산출물을 다시 열거나 실행해 확인하고, 막힌 항목·남은 위험·다음 행동을 기록한다.`n운영 원칙: 모든 대회를 준비하며 주력/비주력으로 나누지 않는다. 실제 고객 데이터는 사용하지 않는다. 일요일 작업은 토요일에 앞당겨 처리한다."
    Add-Event $lines "alefrontier-revised-hack-$index@local" $date "프로젝트 $code" $description
}

# Convert the existing AleFrontier operating plan to the same project naming scheme.
$opsFile = Get-ChildItem "$PSScriptRoot\..\docs" -Filter 'AleFrontier_*.ics' | Select-Object -First 1
if (-not $opsFile) { throw 'AleFrontier operating calendar source not found.' }
$opsSource = Get-Content -Raw -Encoding utf8 $opsFile.FullName
$opsMatches = [regex]::Matches($opsSource, 'DTSTART;VALUE=DATE:(?<date>\d{8})[\s\S]*?SUMMARY:(?<summary>[^\r\n]+)')
$opsIndex = 0
foreach ($match in $opsMatches) {
    $date = [datetime]::ParseExact($match.Groups['date'].Value, 'yyyyMMdd', $null)
    if ($date.DayOfWeek -eq 'Sunday') { $date = $date.AddDays(-1) }
    $task = $match.Groups['summary'].Value -replace '^AleFrontier\s*\|\s*', ''
    $opsIndex++
    $description = "프로젝트명: AleFrontier`n프로젝트 코드: AleFrontier`n분류: 1인 사업 운영·상품 제작·블로그 연계 판매`n세부 작업: $task`n할 일: 세부 작업을 실제 파일·글·검증 기록으로 완료하고 관련 경로와 결정 사항을 남긴다.`n산출물: 세부 작업 결과물, 확인 가능한 파일 또는 URL, 검수 결과, 다음 작업 입력값`n완료 조건: 결과물을 다시 열거나 실행해 확인하고 완료·보류·막힘 상태와 다음 행동을 기록한다.`n운영 원칙: 실제 고객 데이터를 사용하지 않고 외부 게시·판매·결제는 사람 승인 후 진행한다. 일요일 작업은 토요일에 앞당겨 처리한다."
    Add-Event $lines "alefrontier-ops-$opsIndex@local" $date '프로젝트 AleFrontier' $description
}

$phases = @(
    @('2026-08-28', '2026-09-05', 'B', '20개 고유 오퍼의 이름·구매자·범위·가격 단계·납품 형식을 확정한다. 네 Master Product별 다운로드 제품·진단·맞춤 설정·고정 범위 구현 16개와 목적별 번들 4개를 설계한다.', '오퍼 카탈로그 표, 중복 여부 점검표, 채널별 게시 가능 오퍼 매핑'),
    @('2026-10-12', '2026-10-19', 'B-1', '해외 Gig 10개와 크몽·Gumroad·오투잡의 계정, KYC, 정산 수단, 세금 정보, 판매자 대시보드의 실제 등록 한도를 확인한다. 결제·신분증 제출은 사람이 직접 승인한다.', '13개 채널 상태표: 가입/본인인증/정산/세금/실제 한도/막힘 사유'),
    @('2026-09-07', '2026-09-19', 'B-2', 'Excel/CSV Data Cleaning Toolkit의 워크북, Apps Script, 합성 샘플, 엣지 케이스, 안내서, 판매 이미지와 네 가지 오퍼를 검수한다.', '검증 통과 기록, 납품 ZIP, LISTING, 이미지, FAQ, 지원 범위'),
    @('2026-09-21', '2026-10-03', 'B-3', 'Budget & Expense Tracker의 수식, 집계, 경계값, 대시보드, 합성 샘플, 안내서와 네 가지 오퍼를 검수한다.', '재계산 통과 기록, 납품 ZIP, LISTING, 이미지, FAQ, 지원 범위'),
    @('2026-10-05', '2026-10-17', 'B-4', 'Ecommerce Order, Inventory & Reconciliation Dashboard의 데이터 모델, 집계 규칙, 예외 처리, 합성 데이터, 대시보드와 네 가지 오퍼를 제작·검증한다.', '실행 가능한 제품, 테스트 결과, 납품 ZIP, LISTING, 이미지, FAQ'),
    @('2026-10-19', '2026-10-31', 'B-5', 'AI Automation Starter Pack의 승인 흐름, 안전한 샘플 입력, 자동화 예제, 실패 처리, 사용 가이드와 네 가지 오퍼를 제작·검증한다.', '실행 가능한 제품, 안전성 점검, 테스트 결과, 납품 ZIP, LISTING, 이미지, FAQ'),
    @('2026-10-26', '2026-11-07', 'B-6', '번들 4개를 완성하고 해외 10개 Gig 채널용 리스팅을 채널 문법에 맞게 변환한다. 목표 수는 Fiverr 4, Upwork 20, Contra 13, Freelancer 13, Kwork 20, Legiit 13, PeoplePerHour 13, ComeUp 6, Truelancer 13, Zinn Hub 13이다.', '해외 Gig 리스팅 초안 128개, 이미지·가격·요구사항·납품 파일 교차 점검표'),
    @('2026-11-09', '2026-11-09', 'B-7', '전 채널의 공개 가능 여부, 심사 상태, 링크, 가격, 파일, 지원 범위를 최종 확인하고 Go/No-go를 승인한다.', '채널별 승인표와 공개/심사대기/보류 상태, 보류 사유와 후속일'),
    @('2026-11-10', '2026-11-10', 'B-8', '승인된 해외 Gig 리스팅을 공개하거나 심사 제출한다. 미완료·KYC 보류·심사 대기는 공개 완료와 구분해 기록한다.', '해외 Gig 128개 목표 대비 공개·심사대기·보류 실적과 각 URL')
)
$phaseIndex = 0
foreach ($phase in $phases) {
    $start = [datetime]$phase[0]
    $end = [datetime]$phase[1]
    $phaseIndex++
    if ($start -eq $end) {
        Add-Event $lines "alefrontier-revised-sales-$phaseIndex@local" $start ("프로젝트 " + $phase[2]) ("프로젝트명: " + (Get-ProjectName $phase[2]) + "`n프로젝트 코드: " + $phase[2] + "`n할 일: " + $phase[3] + "`n산출물: " + $phase[4] + "`n완료 조건: 산출물을 열어 확인하고 수량·검증 결과·막힘 사유를 기록한다.`n운영 원칙: 일요일은 작업하지 않으며 외부 공개·결제·KYC는 사람 승인 후 진행한다.")
    } else {
        $until = $end.ToString('yyyyMMdd') + 'T235959Z'
        Add-Event $lines "alefrontier-revised-sales-$phaseIndex@local" $start ("프로젝트 " + $phase[2]) ("프로젝트명: " + (Get-ProjectName $phase[2]) + "`n프로젝트 코드: " + $phase[2] + "`n할 일: " + $phase[3] + "`n산출물: " + $phase[4] + "`n당일 완료 조건: 오늘 변경한 파일과 검증 결과를 기록하고 다음 작업의 시작점을 남긴다.`n전체 완료 조건: 정의된 산출물 전부가 검수되고 채널 상태표에 반영된다.`n운영 원칙: 일요일은 작업하지 않으며 외부 공개·결제·KYC는 사람 승인 후 진행한다.") "FREQ=DAILY;UNTIL=$until;BYDAY=MO,TU,WE,TH,FR,SA"
    }
}

$blogPhases = @(
    @('C-1', '크몽', '한국어 다운로드 제품·진단·맞춤 설정·고정 범위 서비스 중 13개를 등록 양식에 맞게 작성하고 블로그 관련 글 CTA를 연결한다.'),
    @('C-2', 'Gumroad', '영문 다운로드 제품·에디션·번들 13개를 작성하고 영문 블로그 관련 글 CTA를 연결한다. 외부에서 이행하는 서비스는 등록하지 않는다.'),
    @('C-3', '오투잡', '검증된 한국어 고정 범위 서비스 13개를 작성하고 관련 블로그 글 CTA를 연결한다.')
)
$blogIndex = 0
foreach ($phase in $blogPhases) {
    $blogIndex++
    $description = "프로젝트명: $(Get-ProjectName $phase[0])`n프로젝트 코드: $($phase[0])`n채널: $($phase[1])`n할 일: $($phase[2])`n산출물: 리스팅 초안 13개, 이미지·가격·납품·지원 범위 점검표, 관련 블로그 링크 목록`n당일 완료 조건: 작성·검수한 수량과 반려 가능 요소를 기록한다.`n전체 완료 조건: 11월 10일 기준 공개·심사대기·보류 수량과 URL이 성과 원장에 남아 있다.`n운영 원칙: 일요일은 작업하지 않으며 플랫폼 심사와 사람 승인을 거친다."
    Add-Event $lines "alefrontier-revised-blog-$blogIndex@local" ([datetime]::Parse('2026-10-26')) ("프로젝트 " + $phase[0]) $description 'FREQ=DAILY;UNTIL=20261107T235959Z;BYDAY=MO,TU,WE,TH,FR,SA'
}

$githubInitial = @(
    @('2026-08-28', 'D', '공개/유료 경계, 저장소 기본 구조, 라이선스, 대표 포트폴리오 인덱스를 설계한다.', '저장소 구조안, 공개 금지 목록, 대표 README 목차'),
    @('2026-09-04', 'D-1', '데이터 클렌징 제품의 합성 예제, 전후 비교, README, 검증 절차를 준비한다.', '합성 CSV, 스크린샷, README, 재현 가능한 검증 결과'),
    @('2026-09-18', 'D-2', '예산·지출 제품의 합성 거래, 계산 정의, 대시보드, 재계산 증거를 반영한다.', '합성 데이터, 계산 정의, 스크린샷, 재계산 결과'),
    @('2026-10-16', 'D-3', '이커머스 제품의 데이터 모델, 집계 검증, 예외 사례와 스크린샷을 반영한다.', '합성 주문·재고·정산, 데이터 모델, 검증 결과, 스크린샷'),
    @('2026-10-30', 'D-4', 'AI 자동화 제품의 승인 흐름, 안전한 입력, 테스트, 실패 처리와 제한 사항을 반영한다.', '안전한 예제, 실행법, 테스트 결과, 제한 사항'),
    @('2026-11-06', 'D-5', '제품 포트폴리오와 데이터 직무 포트폴리오 인덱스의 판매·블로그 링크, 이미지, 실행법을 최종 검수한다.', '대표 README, 프로젝트 인덱스, 정상 링크, 새 환경 재현 결과')
)
$githubIndex = 0
foreach ($item in $githubInitial) {
    $githubIndex++
    $description = "프로젝트명: $(Get-ProjectName $item[1])`n프로젝트 코드: $($item[1])`n할 일: $($item[2])`n산출물: $($item[3])`n완료 조건: 실제 고객 데이터·개인정보·키·토큰·판매용 완제품이 없고, 링크와 검증 절차가 새 환경에서 동작한다.`n활용: 판매 상품 품질 증거와 데이터 관련 직업 포트폴리오에 함께 사용한다.`n공개 원칙: 외부 게시·홍보는 사람 승인 후 진행한다."
    Add-Event $lines "alefrontier-revised-github-initial-$githubIndex@local" ([datetime]::Parse($item[0])) ("프로젝트 " + $item[1]) $description
}

$weeklyStart = [datetime]::Parse('2026-11-13')
$monthlyStart = [datetime]::Parse('2026-12-05')
$quarterlyStart = [datetime]::Parse('2027-01-04')
Add-Event $lines 'alefrontier-github-weekly@local' $weeklyStart '프로젝트 D-6' "프로젝트명: $(Get-ProjectName 'D-6')`n프로젝트 코드: D-6`n주기: 매주 금요일`n할 일: 제품 코드·문서·스크린샷·데이터 직무 사례 변경분을 동기화하고 링크, 테스트, 비밀정보 포함 여부를 점검한다.`n산출물: 커밋 또는 변경 없음 기록, 테스트 결과, 링크 점검 결과, CHANGELOG`n완료 조건: 기본 브랜치가 재현 가능하고 판매·블로그 링크가 정상이며 민감 정보가 없다." 'FREQ=WEEKLY;BYDAY=FR'
Add-Event $lines 'alefrontier-github-monthly@local' $monthlyStart '프로젝트 D-7' "프로젝트명: $(Get-ProjectName 'D-7')`n프로젝트 코드: D-7`n주기: 매월 첫째 토요일`n할 일: README, 대표 스크린샷, 성과 수치, 블로그·판매 링크, 데이터 직무 포트폴리오 설명을 갱신한다.`n산출물: 월간 변경 기록과 최신 대표 화면`n완료 조건: 오래된 설명과 깨진 링크가 없고 신규 성과가 근거와 함께 반영됐다." 'FREQ=MONTHLY;BYDAY=1SA'
Add-Event $lines 'alefrontier-github-quarterly@local' $quarterlyStart '프로젝트 D-8' "프로젝트명: $(Get-ProjectName 'D-8')`n프로젝트 코드: D-8`n주기: 분기 첫째 월요일`n할 일: 저장소 통합·보관, 의존성, 라이선스, 재현성, 기술 부채, 채용·판매 활용도를 검토한다.`n산출물: 유지/통합/보관 결정표와 다음 분기 개선 목록`n완료 조건: 각 저장소의 목적과 다음 관리일이 명확하고 불필요한 공개물이 정리됐다." 'FREQ=MONTHLY;INTERVAL=3;BYDAY=1MO'

$lines.Add('END:VCALENDAR')
$output = "$PSScriptRoot\..\alefrontier_revised_plan_2026.ics"
[IO.File]::WriteAllLines($output, $lines, [Text.UTF8Encoding]::new($false))

$events = [regex]::Matches((Get-Content -Raw $output), 'BEGIN:VEVENT').Count
$sundayDates = [regex]::Matches((Get-Content -Raw $output), 'DTSTART;VALUE=DATE:(?<date>\d{8})') | ForEach-Object {
    [datetime]::ParseExact($_.Groups['date'].Value, 'yyyyMMdd', $null)
} | Where-Object DayOfWeek -eq Sunday
if ($sundayDates) { throw 'Sunday DTSTART found in revised calendar.' }
if ($events -lt 70) { throw "Unexpectedly low event count: $events" }
if ([regex]::Matches((Get-Content -Raw -Encoding utf8 $output), '(?m)^SUMMARY:(?!프로젝트 (?:AleFrontier|A(?:-[1-6])?|B(?:-[1-8])?|C-[1-3]|D(?:-[1-8])?)\r?$)').Count) { throw 'Non-project title found.' }
if ([regex]::Matches((Get-Content -Raw -Encoding utf8 $output), '(?m)^DESCRIPTION:').Count -ne $events) { throw 'Every event must have one description.' }
if ([regex]::Matches((Get-Content -Raw -Encoding utf8 $output), '(?m)^DESCRIPTION:프로젝트명: ').Count -ne $events) { throw 'Every description must start with a project name.' }
if ((Get-Content -Raw -Encoding utf8 $output) -match 'DESCRIPTION:[^\r\n]*END:VEVENT\\n') { throw 'Event boundary leaked into a description.' }
Write-Output "Created $output with $events VEVENT blocks and no Sunday DTSTART values."





