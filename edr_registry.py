import winreg
import time

def get_run_key_snapshot():
    """레지스트리 Run 키의 현재 상태를 스냅샷으로 가져옵니다."""
    run_key_path = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run"
    snapshot = {}
    
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, run_key_path, 0, winreg.KEY_READ) as key:
            count = winreg.QueryInfoKey(key)[1]  # 값의 개수
            for i in range(count):
                name, value, _ = winreg.EnumValue(key, i)
                snapshot[name] = value
    except Exception as e:
        print(f"레지스트리 접근 중 오류 발생: {e}")

    return snapshot

def monitor_registry():
    """레지스트리 Run 키를 모니터링하여 변경 사항을 감지합니다."""
    print (" EDR 레지스트리 검사 시작")
    old_snapshot = get_run_key_snapshot()
    print(f" 현재 등록된 시작 프로그램수: {len(old_snapshot)}\n")
    
    while True:
        time.sleep(5)  # 5초마다 체크
        new_snapshot = get_run_key_snapshot()
        
        for name, value in new_snapshot.items():
            if name not in old_snapshot:
                print(f" [긴급] 레지스트리 변조 감지! (시작 프로그램 무단 등록)")
                print(f"   - 악성 의심 이름: {name}")
                print(f"   - 실행 경로: {value}")
                print(f"   - 조치: 레지스트리 차단 정책을 실행합니다.\n")
                
            old_snapshot = new_snapshot  # 스냅샷 업데이트
            
        for name in old_snapshot_keys():
            if name not in new_snapshot:
                print(f" [정보] 레지스트리 변경 감지: '{name}' 제거됨")
                old_snapshot = new_snapshot  # 스냅샷 업데이트
                
        if __name__ == "__main__":
            monitor_registry()