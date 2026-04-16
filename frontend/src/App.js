import { useState, useRef, useEffect } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);
  const chatEndRef = useRef(null);

  const sendMessage = async () => {
    if (!message.trim()) return;

    const newChat = [...chat, { role: "user", text: message }];
    setChat(newChat);
    setMessage("");

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          messages: newChat.map(m => ({
            role: m.role,
            content: m.text
          }))
        })
      });

      const data = await res.json();

      setChat(prev => [
        ...prev,
        { role: "assistant", text: data.response }
      ]);

    } catch (err) {
      setChat(prev => [
        ...prev,
        { role: "assistant", text: "Backend error ❌" }
      ]);
    }
  };

  // Auto scroll
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chat]);

  // Enter key send
  const handleKey = (e) => {
    if (e.key === "Enter") sendMessage();
  };

  return (
    <div className="app">
      <div className="chat-box">
        {chat.map((msg, i) => (
          <div key={i} className={msg.role === "user" ? "user" : "bot"}>
            {msg.text}
          </div>
        ))}
        <div ref={chatEndRef}></div>
      </div>

      <div className="input-box">
        <input
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          onKeyDown={handleKey}
          placeholder="Type your message..."
        />
        <button onClick={sendMessage}>Send</button>
      </div>
    </div>
  );
}

export default App;