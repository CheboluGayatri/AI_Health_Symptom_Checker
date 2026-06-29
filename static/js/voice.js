// ======================
// VOICE INPUT
// ======================

function startVoice() {

    // Browser Support

    if (
        !("webkitSpeechRecognition" in window) &&
        !("SpeechRecognition" in window)
    ) {

        alert(
            "Speech recognition is not supported in this browser."
        );

        return;
    }

    // Speech Recognition Object

    const SpeechRecognition =
        window.SpeechRecognition ||
        window.webkitSpeechRecognition;

    const recognition =
        new SpeechRecognition();

    // Settings

    recognition.lang = "en-US";

    recognition.continuous = false;

    recognition.interimResults = false;

    recognition.maxAlternatives = 1;

    // Microphone Button

    const micButton =
        document.querySelector(
            ".chat-mic"
        );

    // Listening State

    micButton.style.background =
        "#ef4444";

    micButton.innerHTML =
        '<i class="fa-solid fa-microphone-lines"></i>';

    // Start

    recognition.start();

    // Result

    recognition.onresult =
    function(event) {

        const transcript =
            event.results[0][0].transcript;

        document.getElementById(
            "message"
        ).value = transcript;

        micButton.style.background =
            "#374151";

        micButton.innerHTML =
            '<i class="fa-solid fa-microphone"></i>';
    };

    // Error

    recognition.onerror =
    function(event) {

        console.log(
            "Speech Error:",
            event.error
        );

        micButton.style.background =
            "#374151";

        micButton.innerHTML =
            '<i class="fa-solid fa-microphone"></i>';

        alert(
            "Voice recognition failed."
        );
    };

    // Finished

    recognition.onend =
    function() {

        micButton.style.background =
            "#374151";

        micButton.innerHTML =
            '<i class="fa-solid fa-microphone"></i>';
    };
}