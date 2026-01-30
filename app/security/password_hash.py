from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()

def verfiy_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

def hash_user_password(password):
    return password_hash.hash(password)