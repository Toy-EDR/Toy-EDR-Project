# Logs / 파일 무결성 모니터링 (FIM)

import hashlib
import os
import time

# def는 Define(정의하다)의 줄임말
# def는 앞으로 자주 쓸 것 같은 코드 여러 줄을 하나의 세트로 묶어서 나만의 기능 함수를 새로 만들때 사용함 
def find_my_folder(target_folder):
    file_list = os.listdir(target_folder) 
    return file_list

def get_file_hash(file_path):
    """파일을 열어서 SHA-256 지문(해시값)을 알아내는 마법 함수"""
    try:
        with open(file_path, 'rb') as f:
            data = f.read()
            hash_machine = hashlib.sha256()
            hash_machine.update(data)
            # 기계에서 나온 지문을 우리가 읽을 수 있는 글자(hexdigest)로 바꾸기
            fingerprint = hash_machine.hexdigest()
            return fingerprint
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None
    
    
def scan_file(folder_name):
    # 폴더 안의 모든 파일과 해시값을 정리하는 함수
    file_hashes = {} # 해시값 적을 딕셔너리 만들기
    
    file_list = find_my_folder(folder_name) # 폴더 안의 파일 목록 가져오기
    for file_name in file_list:
        exact_file_path = folder_name + "/" + file_name 
        fingerprint = get_file_hash(exact_file_path) # 파일의 해시값 알아내기
        
        if fingerprint is not None:
            file_hashes[file_name] = fingerprint # 딕셔너리에 파일명과 해시값 저장
            
        return file_hashes
    

def monitor_folder(folder_name, interval=3):
    print(f"Monitoring folder: {folder_name} every {interval} seconds.")
    original_state = scan_file(folder_name)
    
    while True:
        time.sleep(interval)
        
        current_state = scan_file(folder_name)
        
    for file_name, fingerprint in current_state.items():
        if file_name not in original_state:
            print(f"새로운 파일 감지: {file_name}")
        elif original_state[file_name] != fingerprint:
            print(f"수정된 파일 감지: {file_name}")
            
    for old_file in original_state:
        if old_file not in current_state:
            print(f"삭제된 파일 감지: {old_file}")
            
    original_state = current_state # 검사 종료 후 만든 공간에 다음 검사를 위한 새로운 공간으로 덮어둠

if __name__ == "__main__":
    folder_name = "my_folder" 
    
if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f" '{folder_name}' 폴더가 없어서 새로 만들었습니다.")


        monitor_folder(folder_name)

