"""에이버튼용 포트폴리오 PDF: 표지 + 슈퍼캣 보강본 일부(Unity 플레이어블) + 77ST v7 일부(UE 5.7 던전). 입력은 r_sc/ 아래 PDF."""
import pymupdf
BG=(15/255,23/255,27/255); TEAL=(0.12,0.55,0.47); WHITE=(.95,.96,.96); GRAY=(.62,.67,.7)
FONT=r"C:\Windows\Fonts\malgun.ttf"; BOLD=r"C:\Windows\Fonts\malgunbd.ttf"
sc=pymupdf.open("r_sc/sc.pdf"); zz=pymupdf.open("r_sc/z.pdf")
out=pymupdf.open()
W,H=960,540
pg=out.new_page(width=W,height=H); pg.draw_rect(pg.rect,fill=BG,color=None)
pg.insert_font("k",FONT); pg.insert_font("kb",BOLD)
def t(x,y,s,size,font="k",col=WHITE): pg.insert_text((x,y),s,fontsize=size,fontname=font,color=col)
t(60,60,"LEVEL DESIGN PORTFOLIO · PROJECT EA",11,"kb",TEAL)
t(60,150,"플레이어의 판단을 설계하고,",34,"kb"); t(60,198,"블록아웃과 플레이로 검증합니다",34,"kb",TEAL)
t(60,250,"안성찬  |  LEVEL DESIGNER  |  모바일 MMORPG 레벨 디자인 5년",13)
t(60,330,"PART 1   Unity 플레이어블 — 조우·시야·몬스터 행동 설계와 플레이 검증",12,"kb")
t(60,356,"PART 2   UE 5.7 한 런 던전 '제로 개조소' — 방 순서 페이싱·반복 플레이·모듈 키트",12,"kb")
t(60,382,"PART 3   전투 분석 → 몬스터 설계 — 귀무자 보스 프레임 분석과 '잔향' 명세",12,"kb")
t(60,436,"작성 범위 안내",10,"kb",TEAL)
for i,s in enumerate(["· 실무 엔진은 Unity이며, UE 5.7 작업은 개인 프로젝트입니다. 직접 만든 블루프린트는 없습니다.",
  "· 설계·판단은 본인이, 구현 스크립트와 환경 콘셉트 이미지는 AI 도구의 도움을 받았습니다(페이지에 표기).",
  "· 수치는 [제안] 시작값이며 외부 플레이테스트로 검증한 값이 아닙니다."]): t(60,458+i*18,s,10,"k",GRAY)
for n in range(2,9): out.insert_pdf(sc,from_page=n-1,to_page=n-1)
first_uz=out.page_count
for n in (2,3,5,8,9,11,15,16,17,18,19): out.insert_pdf(zz,from_page=n-1,to_page=n-1)
for i in range(first_uz,out.page_count):  # 타사 지원 문구가 든 푸터 교체
    p=out[i]; r=pymupdf.Rect(40,509,420,530)
    p.add_redact_annot(r,fill=BG); p.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_NONE)
    p.insert_font("k",FONT)
    p.insert_text((47.5,523),"AHN SEONGCHAN  |  LEVEL DESIGN PORTFOLIO",fontsize=7.5,fontname="k",color=GRAY)

GOLD=(0.96,0.62,0.2)
def newpage(title, kicker, n):
    p=out.new_page(width=W,height=H); p.draw_rect(p.rect,fill=BG,color=None)
    p.draw_rect(pymupdf.Rect(0,0,W,4),fill=GOLD,color=None)
    p.insert_font("k",FONT); p.insert_font("kb",BOLD)
    p.insert_text((40,34),kicker,fontsize=9,fontname="kb",color=GOLD)
    p.insert_text((40,70),title,fontsize=24,fontname="kb",color=WHITE)
    p.insert_text((47.5,523),"AHN SEONGCHAN  |  LEVEL DESIGN PORTFOLIO",fontsize=7.5,fontname="k",color=GRAY)
    p.insert_text((905,523),f"{n:02d}",fontsize=8,fontname="kb",color=GOLD)
    return p
n0=out.page_count
# 1) 직접 플레이 화면 4장
p=newpage("막기 불가 점프 공격: 아이콘은 도약 0.3초 전에 이미 떠 있었다","PART 3 / 전투 분석 · 귀무자 Way of the Sword 사사키 간류(첫 보스)",n0+1)
caps=["27.2s  보스 몸에 회피(Space) 키 아이콘","27.5s  도약 — 여기서부터 모션이 바뀜","28.1s  착지 타격 — 막기 중 피격","1:02  2페이즈 전환 — 흑빛 얼굴·붉은 체력바"]
cw,ch=300,169
for k in range(4):
    x=40+(k%2)*(cw+16); y=92+(k//2)*(ch+40)
    p.insert_image(pymupdf.Rect(x,y,x+cw,y+ch),filename=f"doc_images/onimusha_{k+1}.jpg")
    p.insert_text((x,y+ch+16),caps[k],fontsize=10,fontname="k",color=GRAY)
tb='처음엔 점프 공격도 막으려다 세 번 크게 맞았고, 이후 점프 = 회피, 근접 = 막기로 대응을 나눠 넘었습니다.\n\n영상을 0.1초 단위로 다시 보니 아이콘 → 타격까지 약 0.9초로 시간은 충분했습니다.\n\n놓친 이유는 아이콘이 화면 폭의 1.3% 정도로 작고 보스 몸·칼과 겹쳤기 때문입니다. 첫 보스라면 예고 길이보다 크기와 위치를 키워야 합니다.'
p.insert_textbox(pymupdf.Rect(40+2*(cw+16)+16,92,W-30,470),tb,fontsize=10.5,fontname="k",color=WHITE)
# 2) 타임라인 슬라이드 이미지
p=newpage("타이밍 분석: 예고 0.9초, 놓친 원인은 크기와 위치","PART 3 / 직접 플레이 영상 · 0.1초 단위",n0+2)
p.insert_image(pymupdf.Rect(130,86,830,86+700*0.5625),filename="doc_images/combat_footage_timeline.png")
# 3) 규칙 4개 + 잔향
p=newpage("분석에서 뽑은 규칙 4개를 몬스터 '잔향'에 적용","PART 3 / 설계 규칙 → 몬스터 적용 (개인 프로젝트, 명세까지)",n0+3)
rows=[("대응이 다르면 모습도 다르게","막기 불가 공격만 아이콘·도약 모션","막기 불가 3종은 몸·무기 전체 붉은 발광, 예고 18f(0.6초) 이상 · 일반 12f 이상"),
("공격마다 정답은 하나","근접 = 막기, 점프 = 회피","근접 연타 = 막기, 범위 = 회피, 파편 = 되받아치기"),
("잘 싸우면 선택지가 늘어난다","막기 성공·연타 → 붕괴일섬","파편 되받아치기 성공 → 그로기 → 큰 공격 기회"),
("페이즈 전환은 겉모습으로","흑빛 얼굴 · 붉은 체력바","HP 50% 각성 — 몸이 떠오르고 잔해가 궤도를 돈다")]
y=96
for i,(a1,b1,c1) in enumerate(rows):
    r=pymupdf.Rect(40,y,W-40,y+70); p.draw_rect(r,fill=(0.09,0.14,0.17),color=None)
    p.draw_rect(pymupdf.Rect(40,y,44,y+70),fill=GOLD if i%2==0 else (0.35,0.65,0.75),color=None)
    p.insert_text((58,y+26),f"0{i+1}",fontsize=14,fontname="kb",color=GOLD)
    p.insert_textbox(pymupdf.Rect(100,y+10,330,y+66),a1,fontsize=12,fontname="kb",color=WHITE)
    p.insert_textbox(pymupdf.Rect(340,y+10,560,y+66),"간류: "+b1,fontsize=10,fontname="k",color=GRAY)
    p.insert_textbox(pymupdf.Rect(570,y+10,W-52,y+66),"잔향: "+c1,fontsize=10,fontname="k",color=WHITE)
    y+=82
note="잔향 몽타주 패턴 6개를 UE5 Montage/Notify 구간으로 명세했고, 규칙 검사 스크립트로 판정 8개가 모두 통과하는 것까지 확인했습니다. 구현·플레이 검증은 하지 않은 설계 명세이며, 실무 엔진은 Unity입니다."
p.insert_textbox(pymupdf.Rect(40,436,W-40,500),note,fontsize=10,fontname="k",color=GRAY)

out.save("안성찬_포트폴리오_에이버튼.pdf"); print(out.page_count)
