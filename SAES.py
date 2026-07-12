S_BOX = [9, 4, 10, 11, 13, 1, 8, 5, 6, 2, 0, 3, 12, 14, 15, 7] # 암호 해독표 

def gf_mult(a, b):
    """GF(2^4) 유한체 상에서의 곱셈 연산 (다항식 x^4 + x + 1 기준)"""
    p = 0
    for _ in range(4):
        if b & 1:
            p ^= a
        a <<= 1
        if a & 0x10:
            a ^= 0x13  
        b >>= 1
    return p & 0x0F

def sub_nibbles(state):
    """4비트 니블 단위 치환"""
    return (S_BOX[(state >> 12) & 0x0F] << 12) | \
           (S_BOX[(state >> 8) & 0x0F] << 8) | \
           (S_BOX[(state >> 4) & 0x0F] << 4) | \
           (S_BOX[state & 0x0F])

def shift_rows(state):
    """행 치환 (니블 1과 니블 3을 스왑)"""
    n0 = (state >> 12) & 0x0F
    n1 = (state >> 8) & 0x0F
    n2 = (state >> 4) & 0x0F
    n3 = state & 0x0F
    return (n0 << 12) | (n3 << 8) | (n2 << 4) | n1

def mix_columns(state):
    """열 섞기 연산"""
    n0 = (state >> 12) & 0x0F
    n1 = (state >> 8) & 0x0F
    n2 = (state >> 4) & 0x0F
    n3 = state & 0x0F
    
    n0_new = n0 ^ gf_mult(4, n1)
    n1_new = gf_mult(4, n0) ^ n1
    n2_new = n2 ^ gf_mult(4, n3)
    n3_new = gf_mult(4, n2) ^ n3
    
    return (n0_new << 12) | (n1_new << 8) | (n2_new << 4) | n3_new

def sub_word(word):
    return (S_BOX[(word >> 4) & 0x0F] << 4) | S_BOX[word & 0x0F]

def rot_word(word):
    return ((word & 0x0F) << 4) | ((word >> 4) & 0x0F)

def key_expansion(key_int):
    """16비트 오리지널 키를 받아 라운드 키 3개(각 16비트) 생성"""
    w0 = (key_int >> 8) & 0xFF
    w1 = key_int & 0xFF
    
    g1 = rot_word(w1)
    g1 = sub_word(g1) ^ 0x80 
    w2 = w0 ^ g1
    w3 = w1 ^ w2
    
    g2 = rot_word(w3)
    g2 = sub_word(g2) ^ 0x30
    w4 = w2 ^ g2
    w5 = w3 ^ w4
    
    return [key_int, (w2 << 8) | w3, (w4 << 8) | w5]

def encrypt_block(block, round_keys):
    """16비트 블록 1개 암호화"""
    state = block ^ round_keys[0]
    
    state = sub_nibbles(state)
    state = shift_rows(state)
    state = mix_columns(state)
    state = state ^ round_keys[1]
    
    state = sub_nibbles(state)
    state = shift_rows(state)
    state = state ^ round_keys[2]
    
    return state

# 3. agent.py에서 호출할 통합 암호화 인터페이스
def encrypt(plain_text, key_bin_str, mode='CBC', iv_bin_str='0000000000000000'):
    """문자열 데이터를 받아 S-AES 암호문(16진수 문자열)으로 반환"""
    key_int = int(key_bin_str, 2)
    round_keys = key_expansion(key_int)
    
    data_bytes = plain_text.encode('utf-8')
    
    if len(data_bytes) % 2 != 0:
        data_bytes += b'\x00'
        
    cipher_blocks = []
    
    if mode == 'CBC':
        prev = int(iv_bin_str, 2)
        for i in range(0, len(data_bytes), 2):
            block = (data_bytes[i] << 8) | data_bytes[i+1]
            block_to_enc = block ^ prev
            enc_block = encrypt_block(block_to_enc, round_keys)
            cipher_blocks.append(f"{enc_block:04x}")
            prev = enc_block
    else:  
        for i in range(0, len(data_bytes), 2):
            block = (data_bytes[i] << 8) | data_bytes[i+1]
            enc_block = encrypt_block(block, round_keys)
            cipher_blocks.append(f"{enc_block:04x}")
            
    return "".join(cipher_blocks)