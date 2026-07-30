# Logs / 파일 무결성 모니터링 (FIM)

import hashlib
import os

# def는 Define(정의하다)의 줄임말
# def는 앞으로 자주 쓸 것 같은 코드 여러 줄을 하나의 세트로 묶어서 나만의 기능 함수를 새로 만들때 사용함 
def find_my_folder(target_folder):
    file_list = os.listdir(target_folder) 
    return file_list

def get_file_hash(file_path):
    """파일을 열어서 SHA-256 지문(해시값)을 알아내는 마법 함수"""
    
    with open(file_path, 'rb') as f:

        data = f.read()
        
        hash_machine = hashlib.sha256()
        hash_machine.update(data)
        
        # 기계에서 나온 지문을 우리가 읽을 수 있는 글자(hexdigest)로 바꾸기
        fingerprint = hash_machine.hexdigest()
        
        return fingerprint
    
if __name__ == "__main__":
    folder_name = "my_folder" 
    
    result = find_my_folder(folder_name)
    
    print(f"'{folder_name}' 폴더 안에는 파일")
    print(result)
    
    if len(result) > 0:
        first_file = result[0] 
        
        exact_path = folder_name + "/" + first_file
        
        file_fingerprint = get_file_hash(exact_path)
        
        print(f"\n '{first_file}' 해시값 채취:")
        print(file_fingerprint)
    