# 실험실 백업 기록

2026-11-04 `experiment-lab-20261104-a3a96f3.bundle`은 비공개 실험실 Git 저장소의 커밋 `a3a96f300b0c40246ed810d8660864d9c5bb6073`까지의 일회성 이력 사본이다. [Google Drive 백업 폴더](https://drive.google.com/drive/folders/12-wnYZbETT8SOREsAjuJ6vOTinwtmszq)에 업로드했다. 이 백업은 Git 추적 파일만 포함하며 기존 AleFrontier 작업 전체, Google Drive 대용량 파일, 인증정보, 기기 설정, 이후 변경 사항은 포함하지 않는다. 자동 백업은 설정하지 않았다.

이 노트북에서 로컬 bundle을 별도 폴더로 복제한 뒤 HEAD와 합성 실험 실행을 확인했다. Drive에 표시된 백업의 SHA-256은 복원 검증한 로컬 bundle과 일치했다. Drive 동기화 폴더와 백업 폴더가 같은 Google 계정에 있어 계정 상실이나 계정 전체 삭제에 대한 독립 백업은 아니다. 외부 저장 장치 또는 별도 계정·제공자가 준비되면 추가 사본과 복원 검증이 필요하다.

복원할 때는 파일을 새 위치에 다운로드한 뒤 `git clone <bundle-파일경로> <새-빈-폴더>`를 사용하고, 해당 커밋과 `lab/data-cleaning-smoke/smoke.py` 실행을 확인한다. 기존 폴더에 덮어쓰지 않는다.
