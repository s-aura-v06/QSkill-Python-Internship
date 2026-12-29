
const messageForm = document.getElementById("messageForm");
const messageInput = document.getElementById("messageInput");
const messageArea = document.getElementById("messageArea");
const sendButton = document.getElementById("sendButton");
const newChatBtn = document.getElementById("newChatBtn");
const welcomeSection = document.getElementById("welcomeSection");

const fileInput = document.getElementById("fileInput");
const attachButton = document.getElementById("attachButton");
const attachmentPreview = document.getElementById("attachmentPreview");
const uploadStatus = document.getElementById("uploadStatus");
const MAX_FILES = 20;
const MAX_FILE_SIZE = 100 * 1024 * 1024;
const MAX_TOTAL_SIZE = 250 * 1024 * 1024;
const ALLOWED_EXTENSIONS = new Set(["pdf", "docx", "txt", "jpg", "jpeg", "png", "webp", "mp4", "mov", "webm", "mpeg", "mpg", "avi"]);

function formatBytes(bytes) {
    if (bytes < 1024) return `${bytes} B`;
    if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`;
    return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
}

function showUploadStatus(message, isError = false) {
    if (!uploadStatus) return;
    uploadStatus.textContent = message;
    uploadStatus.classList.toggle("error", isError);
}

let conversationHistory = [];
let currentMode = "general";
let isWaiting = false;
let selectedFiles = [];


// Configure Markdown
if (typeof marked !== "undefined") {
    marked.setOptions({
        breaks: true,
        gfm: true
    });
}


// Add message to chat interface
function addMessage(role, content) {
    const message = document.createElement("div");
    message.className = `chat-message ${role}-message`;

    const label = document.createElement("div");
    label.className = "message-label";
    label.textContent = role === "user" ? "You" : "✦ Aura AI";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble";

    if (
        role === "assistant" &&
        typeof marked !== "undefined" &&
        typeof DOMPurify !== "undefined"
    ) {
        const parsedHTML = marked.parse(content);
        bubble.innerHTML = DOMPurify.sanitize(parsedHTML);
    } else {
        bubble.textContent = content;
    }

    message.appendChild(label);
    message.appendChild(bubble);

    messageArea.appendChild(message);
    messageArea.scrollTop = messageArea.scrollHeight;

    return message;
}


// Show typing animation
function showTyping() {
    const typing = document.createElement("div");
    typing.className = "chat-message assistant-message";
    typing.id = "typingIndicator";

    const label = document.createElement("div");
    label.className = "message-label";
    label.textContent = "✦ Aura AI";

    const bubble = document.createElement("div");
    bubble.className = "message-bubble typing-indicator";
    bubble.textContent = "Aura AI is thinking...";

    typing.appendChild(label);
    typing.appendChild(bubble);

    messageArea.appendChild(typing);
    messageArea.scrollTop = messageArea.scrollHeight;
}


// Remove typing animation
function removeTyping() {
    const typing = document.getElementById("typingIndicator");
    if (typing) typing.remove();
}


// =====================================
// FILE ATTACHMENT MANAGEMENT
// =====================================


// Open file picker
if (attachButton && fileInput) {
    attachButton.addEventListener("click", function() {
        fileInput.click();
    });
}


// Update actual input file list
function updateAttachmentInput() {
    if (!fileInput) return;

    const dataTransfer = new DataTransfer();

    selectedFiles.forEach(file => {
        dataTransfer.items.add(file);
    });

    fileInput.files = dataTransfer.files;
}


// Render selected attachments
function renderAttachments() {
    if (!attachmentPreview) return;
    attachmentPreview.querySelectorAll("img.attachment-thumb").forEach(img => {
        if (img.src.startsWith("blob:")) URL.revokeObjectURL(img.src);
    });
    attachmentPreview.innerHTML = "";

    selectedFiles.forEach((file, index) => {
        const item = document.createElement("div");
        item.className = "attachment-item";
        const ext = file.name.includes(".") ? file.name.split(".").pop().toLowerCase() : "";

        if (["jpg", "jpeg", "png", "webp"].includes(ext)) {
            const preview = document.createElement("img");
            preview.className = "attachment-thumb";
            preview.alt = `Preview of ${file.name}`;
            preview.src = URL.createObjectURL(file);
            item.appendChild(preview);
        } else {
            const icon = document.createElement("span");
            icon.className = "attachment-file-icon";
            icon.textContent = ["mp4", "mov", "webm", "mpeg", "mpg", "avi"].includes(ext) ? "▶" : "▤";
            item.appendChild(icon);
        }

        const meta = document.createElement("span");
        meta.className = "attachment-meta";
        const fileName = document.createElement("span");
        fileName.className = "attachment-name";
        fileName.textContent = file.name;
        fileName.title = file.name;
        const size = document.createElement("small");
        size.textContent = formatBytes(file.size);
        meta.append(fileName, size);

        const remove = document.createElement("button");
        remove.type = "button";
        remove.className = "attachment-remove";
        remove.textContent = "×";
        remove.title = "Remove file";
        remove.setAttribute("aria-label", `Remove ${file.name}`);
        remove.addEventListener("click", () => {
            selectedFiles.splice(index, 1);
            updateAttachmentInput();
            renderAttachments();
            showUploadStatus(`${selectedFiles.length} file(s) selected.`);
        });

        item.append(meta, remove);
        attachmentPreview.appendChild(item);
    });
}

// Select files
if (fileInput) {
    fileInput.addEventListener("change", function() {
        const incoming = Array.from(this.files);
        let issue = "";
        for (const file of incoming) {
            const ext = file.name.includes(".") ? file.name.split(".").pop().toLowerCase() : "";
            if (!ALLOWED_EXTENSIONS.has(ext)) { issue = `Unsupported file type: ${file.name}`; break; }
            if (file.size === 0) { issue = `${file.name} is empty.`; break; }
            if (file.size > MAX_FILE_SIZE) { issue = `${file.name} exceeds 100 MB.`; break; }
            const exists = selectedFiles.some(old => old.name === file.name && old.size === file.size && old.lastModified === file.lastModified);
            if (!exists && selectedFiles.length >= MAX_FILES) { issue = "Maximum 20 files can be attached."; break; }
            const total = selectedFiles.reduce((sum, old) => sum + old.size, 0) + file.size;
            if (total > MAX_TOTAL_SIZE) { issue = "Combined attachments cannot exceed 250 MB."; break; }
            if (!exists) selectedFiles.push(file);
        }
        updateAttachmentInput();
        renderAttachments();
        showUploadStatus(issue || `${selectedFiles.length} file(s) selected.`, Boolean(issue));
        this.value = "";
        updateAttachmentInput();
    });
}

// Clear selected attachments
function clearAttachments() {
    selectedFiles = [];

    if (fileInput) {
        fileInput.value = "";
    }

    updateAttachmentInput();
    renderAttachments();
}


// =====================================
// SEND MESSAGE + FILES TO FLASK
// =====================================

async function sendMessage(message) {

    if ((!message.trim() && selectedFiles.length === 0) || isWaiting) {
        return;
    }

    isWaiting = true;

    if (sendButton) sendButton.disabled = true;
    if (attachButton) attachButton.disabled = true;

    if (welcomeSection) {
        welcomeSection.style.display = "none";
    }

    // Save current selected files
    const filesToSend = [...selectedFiles];

    // Default message for file-only upload
    const finalMessage = message.trim() ||
        "Please summarize and explain the uploaded documents.";

    // Display user message
    let displayMessage = finalMessage;

    if (filesToSend.length > 0) {
        const fileNames = filesToSend
            .map(file => "📎 " + file.name)
            .join("\n");

        displayMessage += "\n\n" + fileNames;
    }

    addMessage("user", displayMessage);

    const previousHistory = [...conversationHistory];

    conversationHistory.push({
        role: "user",
        content: finalMessage
    });

    showTyping();
    showUploadStatus("Uploading files and waiting for Aura AI…");

    try {

        // Create FormData
        const formData = new FormData();

        formData.append("message", finalMessage);
        formData.append("history", JSON.stringify(previousHistory));
        formData.append("mode", currentMode);

        // Add every selected file
        filesToSend.forEach(file => {
            formData.append("files", file);
        });

        // Send to Flask API
        const response = await fetch("/api/chat", {
            method: "POST",
            body: formData
        });

        let data;
        try { data = await response.json(); }
        catch (_parseError) { data = { error: `Server returned an unreadable response (${response.status}).` }; }

        removeTyping();

        if (!response.ok) {
            throw new Error(
                data.error || "Something went wrong."
            );
        }

        // Display Gemini response
        addMessage("assistant", data.reply);

        conversationHistory.push({
            role: "assistant",
            content: data.reply
        });

        // Clear attachments after successful response
        clearAttachments();
        showUploadStatus("Response received.");

    } catch (error) {

        removeTyping();

        addMessage(
            "assistant",
            "Sorry! " + error.message
        );

        showUploadStatus(error.message || "Request failed. Please try again.", true);
        conversationHistory.pop();

    } finally {

        isWaiting = false;

        if (sendButton) sendButton.disabled = false;
        if (attachButton) attachButton.disabled = false;

        if (messageInput) {
            messageInput.focus();
        }
    }
}


// =====================================
// FORM SUBMIT
// =====================================

if (messageForm) {
    messageForm.addEventListener("submit", function(event) {

        event.preventDefault();

        const message = messageInput.value.trim();

        if (
            (!message && selectedFiles.length === 0) ||
            isWaiting
        ) {
            return;
        }

        messageInput.value = "";
        messageInput.style.height = "auto";

        sendMessage(message);
    });
}


// =====================================
// ENTER TO SEND
// SHIFT + ENTER FOR NEW LINE
// =====================================

if (messageInput) {

    messageInput.addEventListener("keydown", function(event) {

        if (event.key === "Enter" && !event.shiftKey) {

            event.preventDefault();

            messageForm.requestSubmit();
        }
    });

    messageInput.addEventListener("input", function() {

        this.style.height = "auto";

        this.style.height =
            Math.min(this.scrollHeight, 150) + "px";
    });
}


// =====================================
// NEW CHAT
// =====================================

if (newChatBtn) {
    newChatBtn.addEventListener("click", function() {

        if (isWaiting) return;

        conversationHistory = [];

        messageArea.innerHTML = "";

        if (welcomeSection) {
            welcomeSection.style.display = "";
        }

        messageInput.value = "";
        messageInput.style.height = "auto";

        clearAttachments();

        messageInput.focus();
    });
}


// =====================================
// AI TOOL SELECTION
// =====================================

document.querySelectorAll(".tool-item").forEach(button => {

    button.addEventListener("click", function() {

        document.querySelectorAll(".tool-item").forEach(item => {
            item.classList.remove("active");
        });

        this.classList.add("active");

        currentMode = this.dataset.mode || "general";
    });
});


// =====================================
// SUGGESTION CHIPS
// =====================================

document.querySelectorAll(".suggestion-chip").forEach(button => {

    button.addEventListener("click", function() {

        const suggestion = this.textContent
            .replace(/^[✦⌘✎∑]\s*/, "")
            .trim();

        messageInput.value = suggestion;

        messageInput.focus();
    });
});
