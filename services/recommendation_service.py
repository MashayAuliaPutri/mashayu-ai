class RecommendationService:

    def __init__(self):
        self.learning_levels = {
            "beginner": {
                "study_time": "30 menit/hari",
                "difficulty": "Mudah",
                "recommendation": [
                    "Pelajari dasar-dasar terlebih dahulu",
                    "Kerjakan quiz ringan",
                    "Tonton video pembelajaran"
                ]
            },

            "intermediate": {
                "study_time": "1 jam/hari",
                "difficulty": "Menengah",
                "recommendation": [
                    "Mulai latihan soal",
                    "Kerjakan project kecil",
                    "Belajar konsep lebih dalam"
                ]
            },

            "advanced": {
                "study_time": "2 jam/hari",
                "difficulty": "Sulit",
                "recommendation": [
                    "Kerjakan studi kasus",
                    "Buat project besar",
                    "Ajarkan kembali ke orang lain"
                ]
            }
        }

    def get_learning_recommendation(self, score):

        if score <= 40:
            level = "beginner"

        elif score <= 75:
            level = "intermediate"

        else:
            level = "advanced"

        return {
            "level": level,
            "study_plan": self.learning_levels[level]
        }

    def recommend_subject(self, interests):

        subjects = {
            "coding": [
                "Python",
                "Web Development",
                "AI Fundamental"
            ],

            "design": [
                "UI UX Design",
                "Canva Design",
                "Figma"
            ],

            "math": [
                "Aljabar",
                "Statistika",
                "Logika Matematika"
            ]
        }

        result = []

        for interest in interests:
            interest = interest.lower()

            if interest in subjects:
                result.extend(subjects[interest])

        return list(set(result))

    def generate_daily_plan(self, student_name):

        return {
            "student": student_name,

            "daily_plan": [
                {
                    "time": "08:00",
                    "activity": "Belajar materi baru"
                },

                {
                    "time": "10:00",
                    "activity": "Quiz harian"
                },

                {
                    "time": "13:00",
                    "activity": "Latihan soal"
                },

                {
                    "time": "19:00",
                    "activity": "Review materi"
                }
            ]
        }