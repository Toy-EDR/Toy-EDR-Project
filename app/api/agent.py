from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/api/v1/agent", tags=["Agent"])


# -------------------------------------------------------------
# [기능 1] agent / 실시간 로그 수집 API
# -------------------------------------------------------------
@router.post("/logs", status_code=status.HTTP_201_CREATED)
def collect_endpoint_log(log_data: schemas.LogCreate, db: Session = Depends(get_db)):
    """
    에이전트로부터 실시간 단일 원본 로그를 수집하여 DB에 저장합니다.
    """
    # 1. DB에 에이전트 등록 여부 확인
    agent = (
        db.query(models.Agent)
        .filter(models.Agent.agent_id == log_data.agent_id)
        .first()
    )
    if not agent:
        # 등록되지 않은 에이전트인 경우 임시 자동 등록 처리
        agent = models.Agent(agent_id=log_data.agent_id, status="ONLINE")
        db.add(agent)
        db.commit()
        db.refresh(agent)
    else:
        # 에이전트 수신 시간(last_seen) 및 상태 업데이트
        agent.status = "ONLINE"
        db.commit()

    # 2. 원본 로그(EndpointLog) 데이터베이스에 저장
    db_log = models.EndpointLog(
        agent_id=log_data.agent_id,
        event_type=log_data.event_type,
        process_name=log_data.process_name,
        process_path=log_data.process_path,
        cmdline=log_data.cmdline,
        ip_dst=log_data.ip_dst,
        port_dst=log_data.port_dst,
        raw_log=log_data.raw_log,
    )   
    db.add(db_log)
    db.commit()
    db.refresh(db_log)

    return {
        "status": "success",
        "message": "Log stored successfully",
        "log_id": db_log.log_id,
    }
