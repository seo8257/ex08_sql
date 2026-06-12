import streamlit as st
import sqlite3
import pandas as pd
import os

# 페이지 설정
st.set_page_config(
    page_title="학생 성적 관리",
    page_icon="📚",
    layout="wide"
)

# DB 연결
def get_connection():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, "DB", "score.db")
    return sqlite3.connect(db_path)

# 데이터 조회
def load_scores():
    conn = get_connection()

    query = """
    SELECT
        hakbun AS '학번',
        name AS '이름',
        kor AS '국어',
        eng AS '영어',
        math AS '수학',
        total AS '총점',
        ROUND(avg, 2) AS '평균',
        grade AS '학점'
    FROM score
    ORDER BY hakbun
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df

# 화면
st.title("📚 학생 성적 관리 시스템")
st.markdown("---")

try:
    df = load_scores()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("학생 수", len(df))

    with col2:
        st.metric("평균 총점", f"{df['총점'].mean():.1f}")

    with col3:
        st.metric("평균 점수", f"{df['평균'].mean():.1f}")

    with col4:
        st.metric("A 학점", len(df[df["학점"] == "A"]))

    st.subheader("성적 현황")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("학점 분포")

    grade_count = df["학점"].value_counts().sort_index()
    st.bar_chart(grade_count)

except Exception as e:
    st.error(f"데이터를 불러오는 중 오류가 발생했습니다.\n{e}")