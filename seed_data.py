"""실제 개인정보가 없는 가상 기록 14개를 생성합니다."""
from datetime import date,timedelta
import random
import sqlite3
import database as db

def seed(path=db.DB_PATH):
    db.init_db(path)
    rng = random.Random(42)
    count = 0
    for i in range(14):
        d = (date.today()-timedelta(days=i)).isoformat()
        try:
            db.create_record(d,rng.randint(3000,10000),round(rng.uniform(5,9),1),rng.randint(1000,2200),rng.randint(0,60),path=path)
            count += 1
        except sqlite3.IntegrityError:
            pass # 기존 날짜의 기록은 덮어쓰지 않습니다.
    return count

if __name__ == '__main__':
    print(f'가상 기록 {seed()}개 추가 완료')
