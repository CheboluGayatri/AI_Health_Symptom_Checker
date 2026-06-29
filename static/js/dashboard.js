document.addEventListener("DOMContentLoaded", function () {

    const cards = document.querySelectorAll(".card-box");
    const input = document.querySelector(
        "input[name='symptoms']"
    );

    cards.forEach(card => {

        card.addEventListener("click", function () {

            input.value = this.innerText;

        });

    });

});