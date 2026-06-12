import sqlite3
import os
import random

def create_table():
    # 현재 스크립트 위치 기준으로 DB 폴더 경로 설정
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_dir = os.path.join(base_dir, 'DB')
    
    # DB 폴더가 없으면 생성
    os.makedirs(db_dir, exist_ok=True)
    
    # SQLite 데이터베이스 연결 (DB/score.db 파일이 없으면 새로 생성됨)
    db_path = os.path.join(db_dir, 'score.db')
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 학점관리 테이블(score) 생성 SQL 쿼리
    # 학번, 이름, 국어, 영어, 수학, 총점, 평균, 학점
    sql = '''
    CREATE TABLE IF NOT EXISTS score (
        hakbun TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        kor INTEGER,
        eng INTEGER,
        math INTEGER,
        total INTEGER,
        avg REAL,
        grade TEXT
    )
    '''
    
    cursor.execute(sql)
    conn.commit()
    conn.close()
    
    print("학점관리 테이블(score)이 성공적으로 생성되었습니다.")

def generate_random_scores(num=17):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, 'DB', 'score.db')
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    last_names = ['김', '이', '박', '최', '정', '강', '조', '윤', '장', '임', '한', '오', '서', '신', '권', '황', '안', '송', '전', '홍']
    first_names = ['민준', '서준', '도윤', '예준', '시우', '하준', '주원', '지호', '지훈', '준우', '서연', '서윤', '지우', '서현', '하은', '하윤', '민서', '지민', '지유', '채원']
    
    # 기존 데이터 삭제
    cursor.execute("DELETE FROM score")
    
    for i in range(1, num + 1):
        hakbun = f"2026{i:04d}"
        name = random.choice(last_names) + random.choice(first_names)
        kor = random.randint(40, 100)
        eng = random.randint(40, 100)
        math = random.randint(40, 100)
        total = kor + eng + math
        avg = total / 3.0
        
        if avg >= 90:
            grade = 'A'
        elif avg >= 80:
            grade = 'B'
        elif avg >= 70:
            grade = 'C'
        elif avg >= 60:
            grade = 'D'
        else:
            grade = 'F'
            
        sql = '''
        INSERT INTO score (hakbun, name, kor, eng, math, total, avg, grade)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        '''
        cursor.execute(sql, (hakbun, name, kor, eng, math, total, avg, grade))
        
    conn.commit()
    conn.close()
    print(f"\n{num}명의 학생 성적 데이터가 무작위로 생성되어 추가되었습니다.")

def view_scores():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, 'DB', 'score.db')
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM score")
    rows = cursor.fetchall()
    
    print("\n--- 학생 성적 목록 ---")
    print("학번\t이름\t국어\t영어\t수학\t총점\t평균\t학점")
    print("-" * 60)
    for row in rows:
        print(f"{row[0]}\t{row[1]}\t{row[2]}\t{row[3]}\t{row[4]}\t{row[5]}\t{row[6]:.1f}\t{row[7]}")
        
    conn.close()

if __name__ == '__main__':
    create_table()
    generate_random_scores(17)
    view_scores()