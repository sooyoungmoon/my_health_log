# My Health Log
Windows / Python 3.11 / Streamlit / SQLite 개인용 실습 앱.

## 실행
Python 3.11 설치 후 프로젝트 폴더에서 setup.bat, run.bat 순서로 실행합니다. 또는 PowerShell에서:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe seed_data.py
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

seed_data.py 실행은 선택 사항이며 기존 날짜를 덮어쓰지 않습니다. 브라우저에서 http://localhost:8501 접속. Ctrl+C로 종료합니다.

## 단계별 학습
1. database.py: 테이블 생성, SQL CRUD, 연결 및 트랜잭션 확인.
2. validators.py: 날짜와 수치 범위 검증 확인.
3. app.py: 입력 폼, 조회 표, 수정 및 삭제 확인.
4. seed_data.py: 가상 기록 생성.
5. tests/test_app.py: 임시 DB로 자동 검증.

## 테스트
` .\.venv\Scripts\python.exe -m unittest discover -s tests -v `

수동 테스트: 빈 DB 조회, 오늘 기록 저장, 동일 날짜 중복 저장 거부, 음수 및 범위 초과 입력 거부, 기록 수정 후 조회, 삭제 확인 없이 삭제 거부, 확인 후 삭제, 앱 재시작 후 저장 유지. 가상 기록으로만 테스트하세요.

DB는 data/health.db에 저장되며 SQLite 시각 필드는 UTC입니다. 개인용 로컬 실습으로 인증 및 암호화는 제공하지 않습니다. 실제 민감정보를 넣거나 외부에 공개하지 마세요. 검증 범위는 의료 권장 기준이 아닙니다. 날짜당 한 건만 허용합니다.
