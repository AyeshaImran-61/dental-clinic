function LoadingSpinner() {
  return (
    <div className="flex items-center gap-4 py-4">

      <div className="w-12 h-12 rounded-full bg-blue-600 flex items-center justify-center text-white">
        🤖
      </div>

      <div className="bg-white border rounded-2xl px-6 py-4 shadow">

        <div className="flex gap-2">

          <span className="w-3 h-3 rounded-full bg-blue-500 animate-bounce"></span>

          <span
            className="w-3 h-3 rounded-full bg-blue-500 animate-bounce"
            style={{ animationDelay: ".15s" }}
          ></span>

          <span
            className="w-3 h-3 rounded-full bg-blue-500 animate-bounce"
            style={{ animationDelay: ".3s" }}
          ></span>

        </div>

      </div>

    </div>
  );
}

export default LoadingSpinner;