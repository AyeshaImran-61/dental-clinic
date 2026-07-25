import { useState } from "react";

function ChatInput({ onSend, loading }) {

  const [text, setText] = useState("");

  function send() {

    if (!text.trim()) return;

    onSend(text);

    setText("");

  }

  return (

    <div className="flex gap-4 mt-6">

      <input
        className="flex-1 rounded-2xl border border-gray-300 px-5 py-4 outline-none focus:ring-2 focus:ring-blue-500"
        placeholder="Ask about appointments, treatments, timings..."
        value={text}
        disabled={loading}
        onChange={(e) => setText(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") send();
        }}
      />

      <button
        onClick={send}
        disabled={loading}
        className="bg-blue-600 hover:bg-blue-700 text-white px-8 rounded-2xl font-semibold transition shadow-lg"
      >
        Send
      </button>

    </div>

  );
}

export default ChatInput;