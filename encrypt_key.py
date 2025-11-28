"""
API 키 암호화 스크립트
기존 평문 API 키를 암호화하여 저장합니다.
"""
from cryptography.fernet import Fernet
import os
import base64

def generate_key():
    """새로운 암호화 키 생성"""
    return Fernet.generate_key()

def get_or_create_master_key():
    """마스터 키를 가져오거나 생성"""
    master_key_file = "master_key.key"
    
    if os.path.exists(master_key_file):
        # 기존 키 읽기
        with open(master_key_file, "rb") as f:
            return f.read()
    else:
        # 새 키 생성 및 저장
        key = generate_key()
        with open(master_key_file, "wb") as f:
            f.write(key)
        print(f"새로운 마스터 키가 생성되었습니다: {master_key_file}")
        return key

def encrypt_api_key(api_key, master_key):
    """API 키를 암호화"""
    fernet = Fernet(master_key)
    encrypted_key = fernet.encrypt(api_key.encode())
    return encrypted_key

def decrypt_api_key(encrypted_key, master_key):
    """암호화된 API 키를 복호화"""
    fernet = Fernet(master_key)
    decrypted_key = fernet.decrypt(encrypted_key)
    return decrypted_key.decode()

def main():
    # 기존 평문 파일 확인
    plain_file = "openai_key.txt"
    encrypted_file = "openai_key.encrypted"
    
    if os.path.exists(plain_file):
        # 평문 파일 읽기
        with open(plain_file, "r", encoding="utf-8") as f:
            api_key = f.read().strip()
        
        if not api_key:
            print("오류: API 키가 비어있습니다.")
            return
        
        # 마스터 키 가져오기 또는 생성
        master_key = get_or_create_master_key()
        
        # 암호화
        encrypted_data = encrypt_api_key(api_key, master_key)
        
        # 암호화된 파일 저장
        with open(encrypted_file, "wb") as f:
            f.write(encrypted_data)
        
        print(f"✅ API 키가 암호화되어 {encrypted_file}에 저장되었습니다.")
        print(f"⚠️  보안을 위해 {plain_file} 파일을 삭제하는 것을 권장합니다.")
        
        # 평문 파일 삭제 여부 확인
        delete = input(f"{plain_file} 파일을 삭제하시겠습니까? (y/n): ")
        if delete.lower() == 'y':
            os.remove(plain_file)
            print(f"✅ {plain_file} 파일이 삭제되었습니다.")
    else:
        print(f"오류: {plain_file} 파일을 찾을 수 없습니다.")
        print("먼저 openai_key.txt 파일에 API 키를 입력해주세요.")

if __name__ == "__main__":
    main()

