// ==========================================
// NAVBAR ACTIVE MENU
// ==========================================

const navLinks = document.querySelectorAll(".nav-links a");

navLinks.forEach(link => {

    link.addEventListener("click", function() {

        navLinks.forEach(item => {
            item.classList.remove("active");
        });

        this.classList.add("active");

    });

});


// ==========================================
// SMOOTH SCROLL
// ==========================================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {

    anchor.addEventListener("click", function(e) {

        e.preventDefault();

        const target = document.querySelector(
            this.getAttribute("href")
        );

        if(target){

            target.scrollIntoView({
                behavior: "smooth"
            });

        }

    });

});


// ==========================================
// HERO BUTTON ANIMATION
// ==========================================

const heroButton = document.querySelector(".hero-left button");

if(heroButton){

    heroButton.addEventListener("mouseover", () => {

        heroButton.style.transform = "scale(1.05)";

    });

    heroButton.addEventListener("mouseleave", () => {

        heroButton.style.transform = "scale(1)";

    });

}


// ==========================================
// FEATURE CARD ANIMATION
// ==========================================

const cards = document.querySelectorAll(".card");

cards.forEach(card => {

    card.addEventListener("mouseenter", () => {

        card.style.transform = "translateY(-10px)";

    });

    card.addEventListener("mouseleave", () => {

        card.style.transform = "translateY(0px)";

    });

});


// ==========================================
// DARK MODE SIMPLE
// ==========================================

const darkModeButton = document.createElement("button");

darkModeButton.innerText = "Dark Mode";

darkModeButton.style.position = "fixed";
darkModeButton.style.bottom = "20px";
darkModeButton.style.right = "20px";
darkModeButton.style.padding = "12px 20px";
darkModeButton.style.border = "none";
darkModeButton.style.borderRadius = "30px";
darkModeButton.style.background = "#ff4fa1";
darkModeButton.style.color = "white";
darkModeButton.style.cursor = "pointer";

document.body.appendChild(darkModeButton);

let darkMode = false;

darkModeButton.addEventListener("click", () => {

    darkMode = !darkMode;

    if(darkMode){

        document.body.style.background = "#1e1e1e";
        document.body.style.color = "white";

    }else{

        document.body.style.background = "#fff7fb";
        document.body.style.color = "#333";

    }

});


// ==========================================
// LOADING SCREEN
// ==========================================

window.addEventListener("load", () => {

    console.log("MASHAYU AI Loaded Successfully");

});