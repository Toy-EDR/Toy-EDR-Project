# 서버 실행 및 전체 컨트롤 타워
from fastapi import FastAPI
from app.database import engine, Base
from app.api import agent

# 서버 구동 시 models.py에 정의된 모든 테이블을 edr.db 파일에 자동으로 생성합니다.
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EDR Backend API Server",
    description="EDR 에이전트 로그 수집 및 대시보드 백엔드 API",
    version="1.0.0"
)

app.include_router(agent.router)

# 헬스 체크 API (서버가 잘 켜졌는지 테스트하는 용도)
@app.get("/")
def read_root():
    return {"message": "EDR Backend Server is running successfully!"}