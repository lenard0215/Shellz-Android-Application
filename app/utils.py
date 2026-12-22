
import bcrypt

def hash_password(password: str) -> bytes:
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt(rounds=12))
    #hashed_password_str = hashed_password.decode('utf-8')
    print(hashed_password)
    return hashed_password

def verify_password(entered_password: str, stored_hash_password: bytes) -> bool:
        check_entered_password = entered_password.encode('utf-8')
        return bcrypt.checkpw(check_entered_password, stored_hash_password)