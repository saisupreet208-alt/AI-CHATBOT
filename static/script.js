
async function sendMessage() {

    let input = document.getElementById("user-input");

    let message = input.value;

    if(message.trim() === ""){
        return;
    }

    let chatBox = document.getElementById("chat-box");

    let userDiv = document.createElement("div");
    userDiv.className = "user-message";
    userDiv.innerHTML = message;

    chatBox.appendChild(userDiv);

    const response = await fetch("/get_response", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: message
        })

    });

    const data = await response.json();

    let botDiv = document.createElement("div");
    botDiv.className = "bot-message";
    chatBox.scrollTop = chatBox.scrollHeight;
    botDiv.innerHTML = data.response;

    chatBox.appendChild(botDiv);

    input.value = "";

    chatBox.scrollTop = chatBox.scrollHeight;
}    
function quickQuestion(question) {

    document.getElementById("user-input").value = question;

    sendMessage();

}
document.getElementById("user-input").addEventListener("keypress", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

}); 




