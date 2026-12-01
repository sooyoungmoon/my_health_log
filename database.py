"""SQLite 저장소: 화면과 독립적으로 사용할 수 있습니다."""
import sqlite3
from pathlib import Path
from contextlib import contextmanager
from validators import validate

DB_PATH = Path(__file__).resolve().parent / 'data' / 'health.db'

@contextmanager
def connect(path=DB_PATH):
    # 작업 성공 시 커밋, 실패 시 롤백하고 연결을 닫습니다.
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    try:
        with conn:
            yield conn
    finally:
        conn.close()

def init_db(path=DB_PATH):
    with connect(path) as conn:
        conn.execute('''CREATE TABLE IF NOT EXISTS health_records (
            id INTEGER PRIMARY KEY, record_date TEXT NOT NULL UNIQUE,
            steps INTEGER NOT NULL CHECK(steps BETWEEN 0 AND 100000),
            sleep_hours REAL NOT NULL CHECK(sleep_hours BETWEEN 0 AND 24),
            water_ml INTEGER NOT NULL CHECK(water_ml BETWEEN 0 AND 20000),
            exercise_minutes INTEGER NOT NULL CHECK(exercise_minutes BETWEEN 0 AND 1440),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
            updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)''')

def create_record(record_date, steps, sleep_hours, water_ml, exercise_minutes, path=DB_PATH):
    values = (record_date, steps, sleep_hours, water_ml, exercise_minutes)
    validate(*values)
    # ? 자리표시자를 사용하여 SQL과 입력 데이터를 분리합니다.
    with connect(path) as conn:
        return conn.execute('INSERT INTO health_records(record_date,steps,sleep_hours,water_ml,exercise_minutes) VALUES(?,?,?,?,?)', values).lastrowid

def list_records(path=DB_PATH):
    with connect(path) as conn:
        return [dict(row) for row in conn.execute('SELECT * FROM health_records ORDER BY record_date DESC')]

def update_record(record_id, record_date, steps, sleep_hours, water_ml, exercise_minutes, path=DB_PATH):
    values = (record_date, steps, sleep_hours, water_ml, exercise_minutes)
    validate(*values)
    with connect(path) as conn:
        return conn.execute('UPDATE health_records SET record_date=?,steps=?,sleep_hours=?,water_ml=?,exercise_minutes=?,updated_at=CURRENT_TIMESTAMP WHERE id=?', (*values,record_id)).rowcount == 1

def delete_record(record_id, path=DB_PATH):
    with connect(path) as conn:
        return conn.execute('DELETE FROM health_records WHERE id=?',(record_id,)).rowcount == 1
