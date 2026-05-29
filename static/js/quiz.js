let quizData = [];

let currentQuestion = 0;

let score = 0;


// ELEMENTS

const questionElement =
document.getElementById("question");

const optionsElement =
document.getElementById("options");

const scoreElement =
document.getElementById("score");


// FETCH QUIZ

async function fetchQuiz(){

    try{

        const response =
        await fetch("/api/quiz");

        quizData =
        await response.json();

        loadQuestion();

    }catch(error){

        questionElement.innerText =
        "Gagal mengambil quiz.";

        console.error(error);

    }

}


// LOAD QUESTION

function loadQuestion(){

    const currentQuiz =
    quizData[currentQuestion];

    questionElement.innerText =
    currentQuiz.question;

    optionsElement.innerHTML = "";

    currentQuiz.options.forEach(option => {

        const button =
        document.createElement("button");

        button.innerText = option;

        button.classList.add("option-btn");

        button.onclick = () => {

            checkAnswer(option);

        };

        optionsElement.appendChild(button);

    });

}


// CHECK ANSWER

function checkAnswer(selectedAnswer){

    const correctAnswer =
    quizData[currentQuestion].answer;

    if(selectedAnswer === correctAnswer){

        score++;

    }

    currentQuestion++;

    if(currentQuestion < quizData.length){

        loadQuestion();

    }else{

        showResult();

    }

}


// RESULT

function showResult(){

    questionElement.innerText =
    "Quiz Selesai 🎉";

    optionsElement.innerHTML = "";

    scoreElement.innerHTML =
    `Score Kamu: ${score}/${quizData.length}`;

}


// START

fetchQuiz();