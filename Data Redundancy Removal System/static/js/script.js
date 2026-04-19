function sendMessage() {
    let inputField = document.getElementById("userInput");
    let message = inputField.value.trim();
    
    // Don't send empty messages
    if (message === "") return;

    // 1. Show user message
    appendMessage(message, "userText");
    inputField.value = ""; // Clear the input

    // 2. Show the "Typing..." bubble immediately
    let chatbox = document.getElementById("chatbox");
    let typingDiv = document.createElement("div");
    // We add an ID so we can easily find and delete it later
    typingDiv.id = "typingBubble"; 
    typingDiv.className = "botText typing-indicator";
    typingDiv.innerHTML = `<span>Typing</span>
                           <div class='dots'>
                               <div class='dot'></div>
                               <div class='dot'></div>
                               <div class='dot'></div>
                           </div>`;
    chatbox.appendChild(typingDiv);
    chatbox.scrollTop = chatbox.scrollHeight;

    // 3. Prepare data to send to Flask
    let formData = new FormData();
    formData.append("msg", message);

    // 4. Fake a 1-second delay so the user sees the animation!
    setTimeout(() => {
        fetch("/get", {
            method: "POST",
            body: formData
        })
        .then(response => response.json())
        .then(data => {
            // Remove the typing bubble
            let typingBubble = document.getElementById("typingBubble");
            if (typingBubble) typingBubble.remove();
            
            // Show the bot's real response
            appendMessage(data.response, "botText");
        })
        .catch(error => {
            console.error("Error:", error);
            let typingBubble = document.getElementById("typingBubble");
            if (typingBubble) typingBubble.remove();
        });
    }, 1000); // 1000 milliseconds = 1 second
}

function appendMessage(text, className) {
    let chatbox = document.getElementById("chatbox");
    let msgDiv = document.createElement("div");
    msgDiv.className = className;
    
    let span = document.createElement("span");
    span.innerText = text;
    msgDiv.appendChild(span);
    
    chatbox.appendChild(msgDiv);
    
    // Auto-scroll to the bottom
    chatbox.scrollTop = chatbox.scrollHeight;
}

function handleKeyPress(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
}