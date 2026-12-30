import { useEffect, useRef, useState } from "react";
import { MessageCircle, Send, Trophy, Users } from "lucide-react";

import { askAssistant, getErrorMessage } from "../api/client";
import SectionHeading from "../components/SectionHeading";

const GREETING = {
  role: "assistant",
  content: "Hello! I am CricketIQ AI. Ask me anything about PSL, teams, players, or our ML model."
};

function ChatMessage({ message }) {
  const isUser = message.role === "user";

  return (
    <div className={`chat-message ${isUser ? "user-message" : "assistant-message"}`}>
      <div className="message-avatar">
        {isUser ? <Users size={16} /> : <MessageCircle size={16} />}
      </div>

      <div className="message-content">
        <span className="message-role">{isUser ? "You" : "CricketIQ AI"}</span>
        <p>{message.content}</p>

        {message.sources?.length > 0 && (
          <div className="chat-sources">
            <strong>Sources:</strong>

            <div className="source-list">
              {[...new Set(message.sources)].map((source) => (
                <span key={source}>{source}</span>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default function ChatbotSection() {
  const [messages, setMessages] = useState([GREETING]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const listRef = useRef(null);

  useEffect(() => {
    const list = listRef.current;
    list.scrollTo({ top: list.scrollHeight });
  }, [messages, loading]);

  const addMessage = (message) => setMessages((previous) => [...previous, message]);

  const handleSubmit = async (event) => {
    event.preventDefault();
    const question = input.trim();

    if (!question || loading) return;

    addMessage({ role: "user", content: question });
    setInput("");
    setLoading(true);

    try {
      const { answer, sources } = await askAssistant(question);
      addMessage({ role: "assistant", content: answer, sources });
    } catch (error) {
      addMessage({
        role: "assistant",
        content: getErrorMessage(error, "Sorry, something went wrong. Please try again.")
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <section id="chatbot" className="section chatbot-section">
      <SectionHeading
        tag="Retrieval augmented generation"
        title="CricketIQ AI Assistant"
        description="Ask questions about PSL data, team performance, players, and machine learning experiments."
      />

      <div className="panel chatbot-panel">
        <div className="chatbot-header">
          <div className="chatbot-avatar">
            <Trophy size={20} />
          </div>

          <div>
            <h3>CricketIQ AI</h3>
            <span>
              <span className="chat-online-dot"></span>
              AI Assistant
            </span>
          </div>
        </div>

        <div className="chat-messages" ref={listRef} aria-live="polite">
          {messages.map((message, index) => (
            <ChatMessage key={index} message={message} />
          ))}

          {loading && (
            <div className="chat-message assistant-message">
              <div className="message-avatar">
                <MessageCircle size={16} />
              </div>

              <div className="message-content">
                <span className="message-role">CricketIQ AI</span>
                <p className="typing-indicator">Thinking and searching knowledge base...</p>
              </div>
            </div>
          )}
        </div>

        <form className="chat-input-area" onSubmit={handleSubmit}>
          <input
            type="text"
            value={input}
            onChange={(event) => setInput(event.target.value)}
            placeholder="Ask something about PSL..."
            disabled={loading}
            maxLength={1000}
            aria-label="Ask CricketIQ AI a question"
          />

          <button type="submit" disabled={!input.trim() || loading} aria-label="Send message">
            <Send size={18} />
            <span>Send</span>
          </button>
        </form>

        <p className="chat-disclaimer">
          CricketIQ AI answers using the project's available knowledge documents. Verify important
          statistics with the original data.
        </p>
      </div>
    </section>
  );
}
