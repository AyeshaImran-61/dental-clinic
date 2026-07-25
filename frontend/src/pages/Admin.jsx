import { useEffect, useState } from "react";

import AdminNavbar from "../components/AdminNavbar";
import StatCard from "../components/StatCard";
import AppointmentTable from "../components/AppointmentTable";

import {
  getDashboard,
  getAppointments,
} from "../services/api";

function Admin() {
  const [stats, setStats] = useState({
    total_appointments: 0,
    pending: 0,
    confirmed: 0,
    completed: 0,
    cancelled: 0,
  });

  const [appointments, setAppointments] = useState([]);

  const [search, setSearch] = useState("");

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    async function loadData() {
      const token = localStorage.getItem("token");

      if (!token) {
        window.location.href = "/login";
        return;
      }

      try {
        const dashboard = await getDashboard(token);

        const appointmentData = await getAppointments(token);

        setStats(dashboard);

        setAppointments(
          appointmentData.appointments || []
        );
      } catch (error) {
        alert("Session expired. Please login again.");

        localStorage.removeItem("token");

        window.location.href = "/login";
      }

      setLoading(false);
    }

    loadData();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen flex justify-center items-center text-2xl font-bold">
        Loading Dashboard...
      </div>
    );
  }

  const filteredAppointments = appointments.filter((item) =>
    item.full_name.toLowerCase().includes(search.toLowerCase())
  );

  return (
    <>
      <AdminNavbar />

      <div className="min-h-screen bg-gradient-to-br from-slate-100 to-blue-50 p-10">

        <div className="mb-10">

          <h1 className="text-5xl font-bold">
            Dashboard
          </h1>

          <p className="text-gray-500 mt-2">
            Welcome to Rashid Dental Clinic Management System
          </p>

        </div>

        {/* Statistics */}

        <div className="grid lg:grid-cols-5 md:grid-cols-2 gap-8">

          <StatCard
            title="Total"
            value={stats.total_appointments}
            color="text-blue-600"
          />

          <StatCard
            title="Pending"
            value={stats.pending}
            color="text-yellow-500"
          />

          <StatCard
            title="Confirmed"
            value={stats.confirmed}
            color="text-green-600"
          />

          <StatCard
            title="Completed"
            value={stats.completed}
            color="text-purple-600"
          />

          <StatCard
            title="Cancelled"
            value={stats.cancelled}
            color="text-red-600"
          />

        </div>

        {/* Search */}

        <div className="mt-10 mb-6">

          <input
            type="text"
            placeholder="🔍 Search patient by name..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="w-full md:w-96 border border-gray-300 rounded-xl px-4 py-3 shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
          />

        </div>

        {/* Appointment Table */}

        <AppointmentTable
          appointments={filteredAppointments}
        />

      </div>
    </>
  );
}

export default Admin;