import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { login } from "../services/api";

function Login() {
  const navigate = useNavigate();

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");

  async function handleLogin(e) {
    e.preventDefault();

    try {
      const response = await login(username, password);

      localStorage.setItem("token", response.access_token);

      navigate("/admin");
    } catch {
      alert("Invalid username or password.");
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-700 via-blue-600 to-cyan-500 flex items-center justify-center">

      <div className="bg-white rounded-3xl shadow-2xl p-10 w-full max-w-md">

        <div className="text-center mb-8">

          <div className="text-6xl mb-3">
            🦷
          </div>

          <h1 className="text-3xl font-bold">
            Admin Login
          </h1>

          <p className="text-gray-500 mt-2">
            Rashid Dental AI Dashboard
          </p>

        </div>

        <form onSubmit={handleLogin} className="space-y-5">

          <input
            type="text"
            placeholder="Username"
            className="w-full border rounded-xl p-4"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
          />

          <input
            type="password"
            placeholder="Password"
            className="w-full border rounded-xl p-4"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
          />

          <button
            className="w-full bg-blue-600 hover:bg-blue-700 text-white p-4 rounded-xl font-semibold"
          >
            Login
          </button>

        </form>

      </div>

    </div>
  );
}

export default Login;