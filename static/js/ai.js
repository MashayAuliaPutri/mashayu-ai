// ==========================================
// AI CHAT FUNCTION
// ==========================================

async function askAI(){

    const input =
        document.getElementById("ai-input");

    const result =
        document.getElementById("ai-result");

    const question = input.value;

    if(question.trim() === ""){

        alert("Masukkan pertanyaan!");

        return;

    }

    result.innerHTML =
        "AI sedang berpikir...";

    try{

        const response = await fetch("/ask-ai", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                question: question
            })

        });

        const data = await response.json();

        result.innerHTML = `
            <div class="ai-answer">
                ${data.answer}
            </div>
        `;

    }catch(error){

        result.innerHTML =
            "Terjadi kesalahan saat mengambil jawaban AI.";

        console.error(error);

    }

}


// ==========================================
// ENTER KEY SUPPORT
// ==========================================

const aiInput =
    document.getElementById("ai-input");

if(aiInput){

    aiInput.addEventListener("keypress", function(e){

        if(e.key === "Enter"){

            askAI();

        }

    });

}


// ==========================================
// TYPING EFFECT
// ==========================================

function typingEffect(text, element){

    let index = 0;

    element.innerHTML = "";

    function type(){

        if(index < text.length){

            element.innerHTML += text.charAt(index);

            index++;

            setTimeout(type, 20);

        }

    }

    type();

}


// ==========================================
// SAMPLE AI SUGGESTIONS
// ==========================================

const suggestions = [

    "Apa itu Python?",
    "Jelaskan AI sederhana",
    "Buat quiz matematika",
    "Cara belajar coding cepat"
];

const suggestionContainer =
    document.getElementById("suggestions");

if(suggestionContainer){

    suggestions.forEach(item => {

        const button =
            document.createElement("button");

        button.innerText = item;

        button.classList.add("suggestion-btn");

        button.addEventListener("click", () => {

            aiInput.value = item;

            askAI();

        });

        suggestionContainer.appendChild(button);

    });

}