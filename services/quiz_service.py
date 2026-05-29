import random

class QuizService:

    def __init__(self):
        self.quiz_data = {
            "python": [
                {
                    "question": "Apa fungsi dari print() di Python?",
                    "options": [
                        "Menampilkan output",
                        "Menghapus data",
                        "Membuat variabel",
                        "Menghentikan program"
                    ],
                    "answer": "Menampilkan output"
                },
                {
                    "question": "Tipe data untuk angka bulat adalah?",
                    "options": [
                        "string",
                        "float",
                        "integer",
                        "boolean"
                    ],
                    "answer": "integer"
                },
                {
                    "question": "Simbol komentar di Python adalah?",
                    "options": [
                        "//",
                        "#",
                        "/* */",
                        "--"
                    ],
                    "answer": "#"
                }
            ],

            "matematika": [
                {
                    "question": "Hasil dari 5 x 5 adalah?",
                    "options": [
                        "10",
                        "20",
                        "25",
                        "30"
                    ],
                    "answer": "25"
                },
                {
                    "question": "Rumus luas persegi adalah?",
                    "options": [
                        "sisi x sisi",
                        "panjang x lebar",
                        "2 x panjang",
                        "alas x tinggi"
                    ],
                    "answer": "sisi x sisi"
                }
            ]
        }

    def generate_quiz(self, topic):
        topic = topic.lower()

        if topic in self.quiz_data:
            return random.sample(
                self.quiz_data[topic],
                min(3, len(self.quiz_data[topic]))
            )

        return [{
            "question": f"Tidak ada quiz untuk topik {topic}",
            "options": [],
            "answer": ""
        }]

    def check_answer(self, user_answer, correct_answer):
        return user_answer.strip().lower() == correct_answer.strip().lower()

    def calculate_score(self, results):
        score = 0

        for result in results:
            if result["is_correct"]:
                score += 1

        return score