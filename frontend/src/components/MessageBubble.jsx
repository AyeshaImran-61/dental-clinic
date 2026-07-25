function MessageBubble({ sender, message, sources }) {
  const isUser = sender === "user";

  return (
    <div
      className={`flex mb-5 ${
        isUser ? "justify-end" : "justify-start"
      }`}
    >
      {!isUser && (
        <div className="w-12 h-12 rounded-full bg-blue-600 text-white flex items-center justify-center mr-3 text-xl shadow-lg">
          🤖
        </div>
      )}

      <div
        className={`max-w-[75%] rounded-3xl px-5 py-4 shadow-md ${
          isUser
            ? "bg-blue-600 text-white rounded-br-md"
            : "bg-white text-gray-800 rounded-bl-md border"
        }`}
      >
        <p className="leading-7 whitespace-pre-wrap">
          {message}
        </p>

        {!isUser &&
          sources &&
          sources.length > 0 && (
            <div className="mt-4 border-t pt-3">

              <p className="text-xs font-semibold text-gray-500 mb-2">
                Sources
              </p>

              <div className="flex flex-wrap gap-2">

                {sources.map((source, index) => (
                  <span
                    key={index}
                    className="bg-blue-100 text-blue-700 px-3 py-1 rounded-full text-xs"
                  >
                    {source}
                  </span>
                ))}

              </div>

            </div>
          )}
      </div>

      {isUser && (
        <div className="w-12 h-12 rounded-full bg-gray-700 text-white flex items-center justify-center ml-3 text-xl shadow-lg">
          👤
        </div>
      )}
    </div>
  );
}

export default MessageBubble;