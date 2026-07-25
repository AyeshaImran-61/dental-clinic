import { Link } from "react-router-dom";

function AdminNavbar() {

  function logout() {
    localStorage.removeItem("token");
    window.location.href = "/login";
  }

  return (
    <nav className="bg-slate-900 text-white shadow-xl">

      <div className="max-w-7xl mx-auto flex justify-between items-center px-8 py-5">

        <div className="flex items-center gap-3">

          <div className="text-3xl">
            🦷
          </div>

          <div>

            <h1 className="text-2xl font-bold">
              Rashid Dental Admin
            </h1>

            <p className="text-sm text-gray-400">
              Management Dashboard
            </p>

          </div>

        </div>

        <div className="flex gap-4">

          <Link
            to="/"
            className="bg-blue-600 hover:bg-blue-700 px-5 py-2 rounded-xl"
          >
            Home
          </Link>

          <button
            onClick={logout}
            className="bg-red-600 hover:bg-red-700 px-5 py-2 rounded-xl"
          >
            Logout
          </button>

        </div>

      </div>

    </nav>
  );
}

export default AdminNavbar;