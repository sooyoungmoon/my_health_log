"""건강 기록의 입력값을 검사합니다."""
from datetime import date
import math

def validate(record_date, steps, sleep_hours, water_ml, exercise_minutes):
    # 날짜는 ISO 형식이며 미래 날짜는 허용하지 않습니다.
    try:
        d = date.fromisoformat(record_date)
        if d.isoformat() != record_date or not date(1900,1,1) <= d <= date.today():
            raise ValueError()
    except (ValueError, TypeError):
        raise ValueError('기록 날짜를 확인해 주세요.') from None
    for name, value, limit, integer in [('걸음 수',steps,100000,True),('수면 시간',sleep_hours,24,False),('물 섭취량',water_ml,20000,True),('운동 시간',exercise_minutes,1440,True)]:
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value) or not 0 <= value <= limit or (integer and not isinstance(value,int)):
            raise ValueError(f'{name}: 0~{limit} 범위의 올바른 숫자를 입력하세요.')
