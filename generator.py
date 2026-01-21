import secrets
import string

def generate_secure_password(
    length: int = 12, 
    special_chars: bool = True, 
    numbers: bool = True, 
    lowercase: bool = True, 
    uppercase: bool = True
) -> str:
    
    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("Длина должна быть целым числом (int)")
    
    if length < 8:
        raise ValueError("Password length should be at least 8 characters.")
        
    options = [
        (special_chars, string.punctuation),
        (numbers, string.digits),
        (lowercase, string.ascii_lowercase),
        (uppercase, string.ascii_uppercase),
    ]
    
    alphabet = ''.join(charset for enabled, charset in options if enabled)
    
    if not alphabet:
        raise ValueError("Выберите хотя бы один тип символов")
    
    password = ''.join(secrets.choice(alphabet) for _ in range(length))
    return password
