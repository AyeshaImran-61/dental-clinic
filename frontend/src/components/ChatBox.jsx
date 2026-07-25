import { useState, useRef, useEffect } from "react";

import MessageBubble from "./MessageBubble";
import LoadingSpinner from "./LoadingSpinner";

import { sendMessage } from "../services/api";

function ChatBox() {
  const [messages, setMessages] = useState([
    {
      sender: "assistant",
      message:
        "👋 Welcome to Rashid Dental Clinic. How may I help you today?",
      sources: [],
    },
  ]);

  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);

  const sessionId = useRef(crypto.randomUUID());

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  async function handleSend() {
    const text = input.trim();

    if (!text || loading) return;

    setMessages((prev) => [
      ...prev,
      {
        sender: "user",
        message: text,
        sources: [],
      },
    ]);

    setInput("");

    setLoading(true);

    try {
      const response = await sendMessage(
        sessionId.current,
        text
      );

      setMessages((prev) => [
        ...prev,
        {
          sender: "assistant",
          message: response.answer,
          sources: response.sources || [],
        },
      ]);
    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          sender: "assistant",
          message:
            "⚠️ Unable to contact the server. Please try again.",
          sources: [],
        },
      ]);
    }

    setLoading(false);
  }

  return (
    <div className="bg-white rounded-2xl shadow-xl p-6 mt-8">

      <div className="h-[500px] overflow-y-auto pr-2">

        {messages.map((msg, index) => (
          <MessageBubble
            key={index}
            sender={msg.sender}
            message={msg.message}
            sources={msg.sources}
          />
        ))}

        {loading && <LoadingSpinner />}

        <div ref={bottomRef}></div>

      </div>

      <div className="flex gap-3 mt-5">

        <textarea
          rows="2"
          placeholder="Ask about appointments, doctors, treatments..."
          value={input}
          disabled={loading}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter" && !e.shiftKey) {
              e.preventDefault();
              handleSend();
            }
          }}
          className="flex-1 border border-gray-300 rounded-xl px-4 py-3 resize-none outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100"
        />

        <button
          onClick={handleSend}
          disabled={loading}
          className="bg-blue-600 hover:bg-blue-700 disabled:bg-gray-400 text-white px-6 rounded-xl font-semibold transition"
        >
          {loading ? "Sending..." : "Send"}
        </button>

      </div>

    </div>
  );
}

export default ChatBox;