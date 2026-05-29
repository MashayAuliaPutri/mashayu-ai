import os
import uuid
from datetime import datetime


# ==========================================
# GENERATE UNIQUE FILE NAME
# ==========================================

def generate_filename(filename):

    extension = filename.split(".")[-1]

    unique_name = f"{uuid.uuid4()}.{extension}"

    return unique_name


# ==========================================
# FORMAT DATETIME
# ==========================================

def format_datetime(date):

    return date.strftime("%d %B %Y %H:%M")


# ==========================================
# CALCULATE PERCENTAGE
# ==========================================

def calculate_percentage(score, total):

    if total == 0:
        return 0

    return round((score / total) * 100, 2)


# ==========================================
# LEVEL CLASSIFICATION
# ==========================================

def determine_level(score):

    if score >= 85:
        return "Advanced"

    elif score >= 60:
        return "Intermediate"

    return "Beginner"


# ==========================================
# SAVE FILE
# ==========================================

def save_uploaded_file(file, upload_folder):

    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)

    filename = generate_filename(file.filename)

    filepath = os.path.join(
        upload_folder,
        filename
    )

    file.save(filepath)

    return filename


# ==========================================
# GENERATE STUDY TIME
# ==========================================

def estimate_study_time(total_materials):

    minutes = total_materials * 15

    hours = minutes // 60
    remaining_minutes = minutes % 60

    return f"{hours} jam {remaining_minutes} menit"


# ==========================================
# GREETING MESSAGE
# ==========================================

def generate_greeting(username):

    current_hour = datetime.now().hour

    if current_hour < 12:
        greeting = "Selamat Pagi"

    elif current_hour < 18:
        greeting = "Selamat Sore"

    else:
        greeting = "Selamat Malam"

    return f"{greeting}, {username}!"


# ==========================================
# CONVERT SCORE TO GRADE
# ==========================================

def score_to_grade(score):

    if score >= 90:
        return "A"

    elif score >= 80:
        return "B"

    elif score >= 70:
        return "C"

    elif score >= 60:
        return "D"

    return "E"


# ==========================================
# GENERATE RANDOM AVATAR
# ==========================================

def random_avatar():

    avatars = [
        "avatar1.png",
        "avatar2.png",
        "avatar3.png",
        "avatar4.png"
    ]

    import random

    return random.choice(avatars)