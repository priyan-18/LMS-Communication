function sendMessage(staffName) {
    const message = prompt(`Enter your message for ${staffName}:`);
    if (message) {
        alert(`Message sent to ${staffName}: ${message}`);
    }
}
