from pydantic import BaseModel
from typing import Optional
from datetime import datetime

# --- [1] 에이전트 상태 업데이트용 스키마 ---
class AgentCreate(BaseModel):
    agent_id: str
    hostname: Optional[str] = None
    ip_address: Optional[str] = None
    os_info: Optional[str] = None

class AgentResponse(AgentCreate):
    id: int
    status: str
    last_seen: datetime

    class Config:
        from_attributes = True


# --- [2] 실시간 원본 로그 수집용 스키마 ---
class LogCreate(BaseModel):
    agent_id: str          # 어떤 에이전트가 보낸 로그인지 식별
    event_type: str        # PROCESS_START, NETWORK_CONNECT, FILE_CREATE 등
    process_name: Optional[str] = None
    process_path: Optional[str] = None
    cmdline: Optional[str] = None
    ip_dst: Optional[str] = None
    port_dst: Optional[int] = None
    raw_log: str           # 원본 로그 전체 (JSON 문자열 형태)

class LogResponse(LogCreate):
    log_id: int
    timestamp: datetime

    class Config:
        from_attributes = True