import re


# ==========================================
# VALIDATE EMAIL
# ==========================================

def validate_email(email):

    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'

    return re.match(pattern, email)


# ==========================================
# VALIDATE PASSWORD
# ==========================================

def validate_password(password):

    """
    Password rules:
    - Minimal 8 karakter
    - Harus ada huruf besar
    - Harus ada angka
    """

    if len(password) < 8:
        return False, "Password minimal 8 karakter"

    if not re.search(r"[A-Z]", password):
        return False, "Password harus memiliki huruf besar"

    if not re.search(r"\d", password):
        return False, "Password harus memiliki angka"

    return True, "Password valid"


# ==========================================
# VALIDATE USERNAME
# ==========================================

def validate_username(username):

    if len(username) < 3:
        return False, "Username terlalu pendek"

    if len(username) > 20:
        return False, "Username terlalu panjang"

    return True, "Username valid"


# ==========================================
# VALIDATE FILE EXTENSION
# ==========================================

def validate_file_extension(filename):

    allowed_extensions = [
        "pdf",
        "docx",
        "pptx",
        "txt"
    ]

    extension = filename.split(".")[-1].lower()

    if extension not in allowed_extensions:
        return False

    return True


# ==========================================
# VALIDATE QUIZ ANSWER
# ==========================================

def validate_quiz_answer(answer):

    if not answer:
        return False

    if len(answer.strip()) == 0:
        return False

    return True


# ==========================================
# VALIDATE SCORE
# ==========================================

def validate_score(score):

    if score < 0:
        return False

    if score > 100:
        return False

    return True


# ==========================================
# VALIDATE PHONE NUMBER
# ==========================================

def validate_phone_number(phone):

    pattern = r'^08[0-9]{8,11}$'

    return re.match(pattern, phone)


# ==========================================
# VALIDATE REQUIRED FIELD
# ==========================================

def validate_required(value):

    if value is None:
        return False

    if str(value).strip() == "":
        return False

    return True


# ==========================================
# VALIDATE LEARNING STYLE
# ==========================================

def validate_learning_style(style):

    allowed_styles = [
        "Visual",
        "Auditory",
        "Reading",
        "Kinesthetic"
    ]

    return style in allowed_styles