from openai import OpenAI
import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_quiz(topic):

    response = client.chat.completions.create(

        model="gpt-4.1-mini",

        messages=[

            {
                "role": "system",
                "content": "Kamu adalah AI guru pintar."
            },

            {
                "role": "user",
                "content": f"Buatkan quiz tentang {topic}"
            }
        ],

        temperature=0.7,
        max_tokens=500
    )

    return response.choices[0].message.content