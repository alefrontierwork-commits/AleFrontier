from pathlib import Path
from zipfile import ZipFile

source = Path(r"C:\Users\ahnse\OneDrive\바탕 화면\입사 지원\상시공개 포트폴리오\안성찬_경력기술서.docx")
target = Path(r"C:\AleFrontier\outputs\career_history_source_images")
target.mkdir(parents=True, exist_ok=True)
with ZipFile(source) as archive:
    for index, member in enumerate(sorted(name for name in archive.namelist() if name.startswith("word/media/")), 1):
        suffix = Path(member).suffix
        (target / f"image{index}{suffix}").write_bytes(archive.read(member))
print(target)
