"""Streamlit 한글 사용자 화면."""
from datetime import date
import sqlite3
import streamlit as st
import pandas as pd
import database as db

st.set_page_config(page_title='나의 생활 습관 기록장', page_icon='💚', layout='wide')
st.title('💚 나의 생활 습관 기록장')
st.caption('개인용 로컬 기록 도구이며 의료 진단을 제공하지 않습니다.')
db.init_db()
if 'notice' in st.session_state:
    st.success(st.session_state.pop('notice'))
records = db.list_records()

def fields(prefix, row=None):
    # 신규 입력과 수정 화면에서 동일한 입력 양식을 재사용합니다.
    row = row or dict(record_date=date.today().isoformat(),steps=0,sleep_hours=0.0,water_ml=0,exercise_minutes=0)
    d = st.date_input('기록 날짜',date.fromisoformat(row['record_date']),min_value=date(1900,1,1),max_value=date.today(),key=prefix+'date')
    a,b = st.columns(2)
    with a:
        steps = st.number_input('걸음 수 (보)',0,100000,int(row['steps']),key=prefix+'steps')
        water = st.number_input('물 섭취량 (mL)',0,20000,int(row['water_ml']),key=prefix+'water')
    with b:
        sleep = st.number_input('수면 시간 (시간)',0.0,24.0,float(row['sleep_hours']),step=0.1,key=prefix+'sleep')
        exercise = st.number_input('운동 시간 (분)',0,1440,int(row['exercise_minutes']),key=prefix+'exercise')
    return d.isoformat(),steps,sleep,water,exercise

def perform(action, message):
    try:
        if action() is False:
            st.error('기록이 존재하지 않습니다.')
            return
    except ValueError as exc:
        st.error(str(exc)); return
    except sqlite3.IntegrityError:
        st.error('이미 해당 날짜의 기록이 있거나 저장 조건을 위반했습니다.'); return
    except sqlite3.Error:
        st.error('데이터베이스 작업에 실패했습니다.'); return
    st.session_state['notice'] = message
    st.rerun()

if records:
    st.caption('최근 기록: '+records[0]['record_date'])
    for col,(label,key,unit) in zip(st.columns(4),[('걸음 수','steps','보'),('수면 시간','sleep_hours','시간'),('물 섭취량','water_ml','mL'),('운동 시간','exercise_minutes','분')]):
        col.metric(label,f"{records[0][key]:,} {unit}")
menu = st.sidebar.radio('메뉴',['기록 입력','기록 조회','기록 수정','기록 삭제'])
if menu == '기록 입력':
    with st.form('create'):
        values = fields('new')
        if st.form_submit_button('저장'):
            perform(lambda: db.create_record(*values),'기록을 저장했습니다.')
elif not records:
    st.info('저장된 기록이 없습니다.')
elif menu == '기록 조회':
    names = {'record_date':'날짜','steps':'걸음 수 (보)','sleep_hours':'수면 (시간)','water_ml':'물 (mL)','exercise_minutes':'운동 (분)'}
    st.dataframe(pd.DataFrame(records)[list(names)].rename(columns=names),hide_index=True,use_container_width=True)
else:
    mapping = {r['record_date']:r for r in records}
    selected = mapping[st.selectbox('기록 날짜 선택',list(mapping))]
    rid = selected['id']
    if menu == '기록 수정':
        with st.form(f'edit{rid}'):
            values = fields(f'edit{rid}',selected)
            if st.form_submit_button('수정 저장'):
                perform(lambda: db.update_record(rid,*values),'기록을 수정했습니다.')
    else:
        st.warning(f"{selected['record_date']} 기록을 삭제합니다. 복구할 수 없습니다.")
        with st.form(f'delete{rid}'):
            confirm = st.checkbox('삭제에 동의합니다.')
            if st.form_submit_button('삭제'):
                if confirm:
                    perform(lambda: db.delete_record(rid),'기록을 삭제했습니다.')
                else:
                    st.error('삭제 확인을 선택하세요.')
