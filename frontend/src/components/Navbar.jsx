import { Link } from "react-router-dom";

function Navbar() {
  return (
    <header className="sticky top-0 z-50 backdrop-blur-md bg-white/80 border-b border-gray-200 shadow-sm">

      <div className="max-w-7xl mx-auto flex justify-between items-center px-6 py-4">

        {/* Logo */}

        <Link
          to="/"
          className="flex items-center gap-3"
        >
          <div className="w-12 h-12 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-500 flex items-center justify-center text-2xl shadow-lg">

            🦷

          </div>

          <div>

            <h1 className="text-2xl font-bold text-gray-800">
              Rashid Dental AI
            </h1>

            <p className="text-sm text-gray-500">
              Smart Dental Assistant
            </p>

          </div>

        </Link>

        {/* Navigation */}

        <nav className="hidden md:flex items-center gap-8">

          <a
            href="/"
            className="font-medium text-gray-700 hover:text-blue-600 transition"
          >
            Home
          </a>

          <a
            href="#chat"
            className="font-medium text-gray-700 hover:text-blue-600 transition"
          >
            AI Assistant
          </a>

          <a
            href="#services"
            className="font-medium text-gray-700 hover:text-blue-600 transition"
          >
            Services
          </a>

          <Link
            to="/login"
            className="bg-blue-600 hover:bg-blue-700 text-white px-5 py-3 rounded-xl shadow-lg transition"
          >
            Admin Login
          </Link>

        </nav>

      </div>

    </header>
  );
}

export default Navbar;