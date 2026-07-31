# Scan / 시그니처 탐지 미니 yara
import os

SIGNATURE = ""

def scan_file(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
             content = f.read()
             if SIGNATURE in content:
                return True
             else:
                return False
            
    except Exception as e:
        print(f"에러 발생: {e}")
        return False
    
def scan_all_files(folder_name):
    print(f"'{folder_name}' 폴더 안의 모든 파일을 검사합니다.\n")
    
    file_list = os.listdir(folder_name) # 폴더 안의 파일 출석부 챙기기
    for file_name in file_list:
        exact_path = folder_name + "/" + file_name
        is_virus = scan_file(exact_path)
        
        if is_virus == True:
            print(f"악성코드 감지: {file_name}")
        else:
            print(f"정상 파일: {file_name}")
            
if __name__ == "__main__":
    folder_name = "my_folder"
    
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)
        print(f" '{folder_name}' 폴더가 없어서 새로 만들었습니다.")
    
    scan_all_files(folder_name)
    