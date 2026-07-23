# DB 테이블 구조 정의 (SQLAlchemy)
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, BigInteger
from sqlalchemy.sql import func
from app.database import Base

# 1. agents (에이전트 관리 테이블)
class Agent(Base):
    __tablename__ = "agents"

    agent_id = Column(String(50), primary_key=True, index=True)
    status = Column(String(15), default="OFFLINE")
    last_seen = Column(DateTime(timezone=True), onupdate=func.now())

# 2. endpoint_logs (원본 로그 적재 테이블)
class EndpointLog(Base):
    __tablename__ = "endpoint_logs"

    log_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    agent_id = Column(String(50), ForeignKey("agents.agent_id"))
    timestamp = Column(DateTime(timezone=True), default=func.now())
    event_type = Column(String(20))
    process_name = Column(String(100))
    process_path = Column(Text)
    pid = Column(Integer)
    cmdline = Column(Text, nullable=True)
    ip_dst = Column(String(45), nullable=True)
    port_dst = Column(Integer, nullable=True)
    raw_log = Column(Text, nullable=True)

# 3. alerts (위협 탐지 결과 테이블)
class Alert(Base):
    __tablename__ = "alerts"

    alert_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    agent_id = Column(String(50), ForeignKey("agents.agent_id"))
    severity = Column(String(15))
    rule_name = Column(String(50))
    message = Column(Text)
    detected_at = Column(DateTime(timezone=True), default=func.now())