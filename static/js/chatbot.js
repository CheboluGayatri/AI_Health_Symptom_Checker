// ======================
// SEND MESSAGE
// ======================

function sendMessage() {

    let input =
        document.getElementById("message");

    let message =
        input.value.trim();

    if(message === "")
        return;

    let messages =
        document.getElementById(
            "messages"
        );

    // User Message

    messages.innerHTML += `
        <div class="user-row">

            <div class="user-message">
                ${message}
            </div>

        </div>
    `;

    // Typing Animation

    messages.innerHTML += `
        <div class="bot-row"
             id="typing">

            <div class="bot-avatar">
                🤖
            </div>

            <div class="typing">

                <span></span>
                <span></span>
                <span></span>

            </div>

        </div>
    `;

    messages.scrollTop =
        messages.scrollHeight;

    fetch("/ask", {

        method: "POST",

        headers: {
            "Content-Type":
            "application/x-www-form-urlencoded"
        },

        body:
            "message=" +
            encodeURIComponent(message)

    })

    .then(response => response.json())

    .then(data => {

        let typing =
            document.getElementById(
                "typing"
            );

        if(typing)
            typing.remove();

        messages.innerHTML += `
            <div class="bot-row">

                <div class="bot-avatar">
                    🤖
                </div>

                <div class="assistant-message">

                    ${data.response}

                </div>

            </div>
        `;

        messages.scrollTop =
            messages.scrollHeight;
    })

    .catch(error => {

        let typing =
            document.getElementById(
                "typing"
            );

        if(typing)
            typing.remove();

        messages.innerHTML += `
            <div class="bot-row">

                <div class="bot-avatar">
                    ⚠️
                </div>

                <div class="assistant-message">

                    Unable to connect to AI assistant.

                </div>

            </div>
        `;
    });

    input.value = "";

    input.focus();
}


// ======================
// ENTER KEY
// ======================

document.addEventListener(
    "DOMContentLoaded",
    function(){

        let input =
            document.getElementById(
                "message"
            );

        input.addEventListener(
            "keypress",
            function(e){

                if(e.key === "Enter"){

                    e.preventDefault();

                    sendMessage();
                }
            }
        );
    }
);


// ======================
// NEW CHAT
// ======================

function newChat(){

    fetch("/clear_chat")

    .then(response =>
        response.json()
    )

    .then(data => {

        document.getElementById(
            "messages"
        ).innerHTML = `

            <div class="bot-row">

                <div class="bot-avatar">
                    🤖
                </div>

                <div class="assistant-message">

                    Hello 👋

                    <br><br>

                    I am your AI Health Assistant.

                    <br><br>

                    Please describe your symptoms.

                </div>

            </div>
        `;
    });
}