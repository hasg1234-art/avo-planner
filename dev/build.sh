#!/bin/sh
# dev/src.html 의 __LOGO__ 를 로고로 바꿔 시험판 index를 만들고, PWA 묶음(index.html·sw.js·manifest)을 다시 만듭니다.
cd "$(dirname "$0")/.."
python3 -c "s=open('dev/src.html').read();l=open('dev/logo_s.b64').read().strip();open('dev/artifact.html','w').write(s.replace('__LOGO__',l))"
echo "dev/artifact.html 생성 — mkpwa.py 의 경로를 맞춰 실행하면 루트 index.html·sw.js 가 갱신됩니다."
