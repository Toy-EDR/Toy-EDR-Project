# DB 연결 및 세션 관리
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite 데이터베이스 파일 저장 경로 설정 (EDR 폴더 바로 밑에 edr.db 파일이 생깁니다)
SQLALCHEMY_DATABASE_URL = "sqlite:///./edr.db"

# 데이터베이스 엔진 생성
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, 
    connect_args={"check_same_thread": False}  # SQLite를 사용할 때 필요한 설정입니다.
)

# 데이터베이스와 주고받을 세션(연결 통로)을 만드는 도구
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 나중에 models.py에서 DB 테이블을 만들 때 상속받을 기본 클래스
Base = declarative_base()

# API가 실행될 때 DB 연결 세션을 열고, 일이 끝나면 닫아주는 헬퍼 함수
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()