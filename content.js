function getEmailContent() {
    let el = document.querySelector(".a3s.aiL");
    return el ? el.innerText : null;
}

function insertReply(text) {
    let replyBtn = document.querySelector('[aria-label="Reply"]');
    if (replyBtn) replyBtn.click();

    setTimeout(() => {
        let box = document.querySelector('[role="textbox"]');
        if (box) {
            box.focus();
            document.execCommand("insertText", false, text);
        }
    }, 1500);
}

chrome.runtime.onMessage.addListener((req, sender, sendResponse) => {

    if (req.action === "GET_EMAIL") {
        let email = getEmailContent();
        sendResponse({ email });
    }

    if (req.action === "INSERT_REPLY") {
        insertReply(req.text);
    }
});