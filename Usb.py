# Device / USB 연결 및 제어 감지 (매체 제어 스캐너)

import wmi
import time
import requests

    
class EDRUsbAgent:
        
        def __init__(self, agent_id, server_url):
            self.agent_id = agent_id
            self.server_url = server_url
            self.wmi_interface = wmi.WMI()
            self.monitor_usb_events()
            print(f" EDR Agent ({self.agent_id}) 준비완료")
            
        def generate_timestamp(self):
            """현재 시간을 YYYY-MM-DD HH:MM:SS 형식으로 반환"""
            from datetime import datetime
            return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        def send_alert_to_server(self, event_type, device_name):
            payload = {
                "agent_id": self.agent_id, # 명찰 번호
                "timestamp": self.generate_timestamp(), # 방금 만든 현재 시간
                "event_type": "USB_INSERTED" if event_type == 2 else "USB_REMOVED", # 이벤트 종류 (연결/제거)
                "device_name": device_name, # 장치 이름
                "action_taken": "BLOCKED" if event_type == 2 else "NONE", # 조치 여부 (차단/허용)
                "risk_level": "HIGH" if event_type == 2 else "INFO" # 위험도 (꽂히면 높음!)
            }
            
            print(f"서버로 전송: {payload}")
            
            try:
                # 실제 서버 전송 로직 (예: requests.post(self.server_url, json=payload))은 테스트 모드에서는 생략
                print("✅ [Simulation] (현재는 테스트 모드라 진짜로 전송하지는 않았습니다)")
            except Exception as e:
                print(f"⚠️ [Error] 서버 통신 실패: {e}")
                
        # 물리력 행사(USB 차단) / 구현 필요
        def block_usb_device(self, device_name):
            print(f" [Action] USB 장치 '{device_name}' 차단 시도 중...")
            # 실제 USB 차단 로직은 OS 및 환경에 따라 다르므로 여기서는 시뮬레이션
            print(f" [Simulation] USB 장치 '{device_name}' 차단 완료 (실제 차단은 구현 필요)")
            
        
        # CCTV 감시
        def monitor_usb_events(self):
            """USB 연결/제거 이벤트를 실시간으로 감지"""
            print("USB 이벤트 모니터링 시작")
            watcher = self.wmi_interface.Win32_USBControllerDevice.watch_for(
                notification_type="Creation",  # USB 연결 이벤트
                delay_secs=1
            )
            
            while True:
                try:
                    os_event = watcher()
                    
                    event_type = os_event.EventType  # 2: 연결, 3: 제거
                    device_name = os_event.Dependent.Caption  # 장치 이름
                    
                    if event_type == 2:  # USB 연결
                        print(f" USB 장치 연결 감지: {device_name}")
                        self.send_alert_to_server(event_type, device_name)
                        self.block_usb_device(device_name)  # USB 차단 시도
                        
                    elif event_type == 3:  # USB 제거
                        print(f" USB 장치 제거 감지: {device_name}")
                        self.send_alert_to_server(event_type, device_name)
                        
                except Exception as e:
                    print(f" [Error] USB 이벤트 감지 중 오류 발생: {e}")
                    time.sleep(10)  # 오류 발생 시 잠시 대기 후 재시도
if __name__ == "__main__":
    
    AGENT_ID = "PC-USER-01"
    SERVER_API_URL = "http://localhost:8080/api/v1/agent/usb"
    
    agent = EDRUsbAgent(agent_id=AGENT_ID, server_url=SERVER_API_URL)
    agent.monitor_usb_events()  # USB 이벤트 모니터링 시작