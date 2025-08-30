def check_password_strength(password:str):
    p_word = len(password)
    status = "Strong password" if p_word > 8 else "Weak password"
    return status
passcode = '7ik~wvvj!:J3&t'
print(check_password_strength(passcode))

