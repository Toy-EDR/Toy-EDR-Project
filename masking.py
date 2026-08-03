import re

def mask_string(input_string: str, mask_char: str = "*", unmasked_start: int = 0, unmasked_end: int = 0) -> str:
    
    if len(input_string) <= unmasked_start + unmasked_end:
        return input_string 
    
    start_part = input_string[:unmasked_start]
    end_part = input_string[-unmasked_end:] if unmasked_end > 0 else ""
    mask_length = len(input_string) - unmasked_start - unmasked_end
    masked_part = mask_char * mask_length
    
    return start_part + masked_part + end_part


def mask_all_private_info(log_text: str) -> str:
    
    masked_text = log_text
    
    jumin_pattern = r"(\d{6})-(\d{7})"
    
    license_pattern = r"([가-힣]{2}|\d{2})-(\d{2})-(\d{6})-(\d{2})"
    
    passport_pattern = r"([a-zA-Z]{1,2})([a-zA-Z0-9]{7,8})"
    
    card_pattern = r"(\d{4})[-]?(\d{4})[-]?(\d{4})[-]?(\d{3,4})"
    
    email_pattern = r"([a-zA-Z0-9._%+-]{2})([a-zA-Z0-9._%+-]+)(@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})"
    
    account_pattern = r"(\d{3,6}[-]\d{2,6}[-])(\d{5})"
    
    ip_pattern = r"(\d{1,3}\.\d{1,3}\.)(\d{1,3}\.\d{1,3})"
    
   # 주민/외국인번호: 뒤 7자리 마스킹
    masked_text = re.sub(jumin_pattern, r"\1-*******", masked_text)
    
    # 운전면허: 뒤 6자리, 2자리 마스킹
    masked_text = re.sub(license_pattern, r"\1-\2-******-**", masked_text)
    
    # 여권: 알파벳 제외 뒤 전부 마스킹
    masked_text = re.sub(passport_pattern, lambda m: m.group(1) + "*" * len(m.group(2)), masked_text)
    
    # 신용카드: 가운데 8자리 마스킹 (\1, \4 유지)
    masked_text = re.sub(card_pattern, r"\1-****-****-\4", masked_text)
    
    # 이메일: 앞 2글자(\1)와 도메인(\3) 유지, 중간(\2)을 길이만큼 마스킹
    masked_text = re.sub(email_pattern, lambda m: m.group(1) + "*" * len(m.group(2)) + m.group(3), masked_text)

    # 계좌번호: 앞부분(\1) 유지, 뒤 5자리(\2) 마스킹
    masked_text = re.sub(account_pattern, r"\1*****", masked_text)

    # IP 주소: 앞의 두 덩어리(\1) 유지, 뒤 두 덩어리를 ***.*** 처리
    masked_text = re.sub(ip_pattern, r"\1***.***", masked_text)
    
    return masked_text

if __name__ == "__main__":
    test_string = "주민번호: 900101-1234567, 운전면허: 12-34-567890-12, 여권: AB1234567, 신용카드: 1234-5678-9012-3456, 이메일: john.doe@example.com, 계좌번호: 123-456-78901, IP 주소: 192.168.1.1"
    
    print(" 개인정보 노출 ")
    for log in test_string.split(", "):
        print(log)
        
    print("\n 개인정보 마스킹 ")
    print(mask_all_private_info(test_string))
    for log in test_string.split(", "):
        result = mask_all_private_info(log)
        print(result)
        
