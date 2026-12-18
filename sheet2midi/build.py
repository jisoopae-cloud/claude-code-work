#!/usr/bin/env python3
"""src/app.html 의 PDF.js 자리표시자를 실제 라이브러리로 채워 단일 파일 sheet2midi.html 을 만든다.
사용: python3 build.py <pdfjs-dist 디렉터리(build/pdf.min.js 포함)>"""
import sys, pathlib
root = pathlib.Path(__file__).parent
pd = pathlib.Path(sys.argv[1]) / "build"
esc = lambda s: s.replace("</script", "<\\/script")
html = (root / "src" / "app.html").read_text(encoding="utf-8")
html = html.replace("/*PDFJS*/", esc((pd / "pdf.min.js").read_text(encoding="utf-8")))
html = html.replace("/*PDFWORKER*/", esc((pd / "pdf.worker.min.js").read_text(encoding="utf-8")))
(root / "sheet2midi.html").write_text(html, encoding="utf-8")
print("built", (root / "sheet2midi.html").stat().st_size // 1024, "KB")
