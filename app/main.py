# 서버 실행 및 전체 컨트롤 타워
from fastapi import FastAPI
from app.database import engine
from app import models

# 서버 구동 시 models.py에 정의된 모든 테이블을 edr.db 파일에 자동으로 생성합니다.
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EDR Backend System",
    description="유림의 EDR 백엔드 API 서버입니다.",
    version="1.0.0"
)

# 헬스 체크 API (서버가 잘 켜졌는지 테스트하는 용도)
@app.get("/")
def read_root():
    return {"message": "EDR Backend Server is running successfully!"}