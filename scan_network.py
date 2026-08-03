import psutil
import time
from datetime import datetime

def scan_network():
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n[스캔 시간: {now}] 네트워크 상태를 스캔합니다...")
    
    print("-" * 105)
    print(f"{'프로그램 이름(Process)':<20} | {'PID':<6} | {'내 주소(Local)':<22} | {'상대방 주소(Remote)':<22} | {'상태(Status)'}")
    print("-" * 105)
    
try:
        connections = psutil.net_connections(kind='inet') # kind = inet은 인터넷 통신인 ipv4와 ipv6만 보겠다는 의미
    
        for conn in connections:
            if conn.status == 'ESTABLISHED':
                local_address = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else "N/A"
                remote_address = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else "N/A"
                
                pid = conn.pid
                process_name = psutil.Process(pid).name() if pid else "N/A"
                
                if pid:
                    try:
                        p = psutil.Process(pid)
                        process_name = p.name()
                    except psutil.NoSuchProcess:
                        process_name = "종료된 프로그램"
                    except psutil.AccessDenied:
                        process_name = "권한 없음"
                        
                print(f"{process_name:<20} | {pid:<6} | {local_address:<22} | {remote_address:<22} | {conn.status}")
                
except psutil.AccessDenied:
    print("권한이 부족하여 일부 정보를 가져올 수 없습니다. 관리자 권한으로 실행해 주세요.")
except Exception as e:
    print(f"에러 발생: {e}")
    
if __name__ == "__main__":
    print("EDR 네트워크 감시기 작동")
    print("네트워크 상태를 5초마다 스캔합니다. 종료하려면 Ctrl+C를 누르세요.")
    
    while True:
        scan_network()
        time.sleep(5)