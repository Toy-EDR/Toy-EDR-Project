import platform
import psutil
import json
import SAES

def get_system_info():
    """명세서 1번: 시스템 기본 정보 수집"""
    sys_info = {
        "os_version": platform.system() + " " + platform.release(),
        "hostname": platform.node(),                               
        "username": psutil.users()[0].name if psutil.users() else "Unknown" 
    }
    return sys_info

def get_process_list():
    """명세서 2번: 프로세스 정보 수집"""
    process_list = []
    
    for proc in psutil.process_iter(['pid', 'name', 'exe']):
        try:
            if proc.info['exe']: 
                process_list.append(proc.info)
            if len(process_list) >= 5: 
                break
        # 윈도우 보안상 접근이 거부되는 프로세스는 에러를 내지 않고 그냥 무시(pass)합니다.
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
            
    return process_list

if __name__ == "__main__":
    print("=== 시스템 기본 정보 ===")
    print(json.dumps(get_system_info(), indent=4, ensure_ascii=False))

    print("\n=== 실행 중인 프로세스 (상위 3개) ===")
    print(json.dumps(get_process_list(), indent=4, ensure_ascii=False))