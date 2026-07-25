import { useState } from "react";

import {
  updateAppointmentStatus,
  deleteAppointment,
} from "../services/api";

function AppointmentTable({ appointments }) {
  const token = localStorage.getItem("token");

  const [loadingId, setLoadingId] = useState(null);

  function getStatusStyle(status) {
    switch (status) {
      case "Pending":
        return "bg-yellow-100 text-yellow-700";

      case "Confirmed":
        return "bg-green-100 text-green-700";

      case "Completed":
        return "bg-blue-100 text-blue-700";

      case "Cancelled":
        return "bg-red-100 text-red-700";

      default:
        return "bg-gray-100 text-gray-700";
    }
  }

  async function handleStatus(id, status) {
    try {
      setLoadingId(id);

      await updateAppointmentStatus(
        token,
        id,
        status
      );

      alert("Appointment updated.");

      window.location.reload();

    } catch {
      alert("Unable to update appointment.");
    }

    setLoadingId(null);
  }

  async function handleDelete(id) {

    const ok = window.confirm(
      "Delete this appointment?"
    );

    if (!ok) return;

    try {

      setLoadingId(id);

      await deleteAppointment(token, id);

      alert("Appointment deleted.");

      window.location.reload();

    } catch {

      alert("Unable to delete appointment.");

    }

    setLoadingId(null);
  }

  return (
    <div className="bg-white rounded-2xl shadow-lg mt-8 overflow-hidden">

      <div className="bg-blue-700 text-white px-6 py-4">

        <h2 className="text-2xl font-bold">
          Patient Appointments
        </h2>

        <p className="text-blue-100 text-sm mt-1">
          Total Appointments: {appointments.length}
        </p>

      </div>

      <div className="overflow-x-auto">

        <table className="min-w-full">

          <thead className="bg-gray-100">

            <tr>

              <th className="px-4 py-3">ID</th>
              <th className="px-4 py-3">Patient</th>
              <th className="px-4 py-3">Phone</th>
              <th className="px-4 py-3">Date</th>
              <th className="px-4 py-3">Time</th>
              <th className="px-4 py-3">Reason</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Actions</th>

            </tr>

          </thead>

          <tbody>

            {appointments.length === 0 ? (

              <tr>

                <td
                  colSpan="8"
                  className="text-center py-8"
                >
                  No appointments found.
                </td>

              </tr>

            ) : (

              appointments.map((appointment) => (

                <tr
                  key={appointment.id}
                  className="border-t hover:bg-gray-50"
                >

                  <td className="px-4 py-4">
                    #{appointment.id}
                  </td>

                  <td className="px-4 py-4">
                    {appointment.full_name}
                  </td>

                  <td className="px-4 py-4">
                    {appointment.phone}
                  </td>

                  <td className="px-4 py-4">
                    {appointment.preferred_date}
                  </td>

                  <td className="px-4 py-4">
                    {appointment.preferred_time}
                  </td>

                  <td className="px-4 py-4">
                    {appointment.reason}
                  </td>

                  <td className="px-4 py-4">

                    <select
                      disabled={loadingId === appointment.id}
                      defaultValue={appointment.status}
                      className={`rounded-lg px-3 py-2 border ${getStatusStyle(
                        appointment.status
                      )}`}
                      onChange={(e) =>
                        handleStatus(
                          appointment.id,
                          e.target.value
                        )
                      }
                    >
                      <option>Pending</option>
                      <option>Confirmed</option>
                      <option>Completed</option>
                      <option>Cancelled</option>
                    </select>

                  </td>

                  <td className="px-4 py-4">

                    <button
                      disabled={loadingId === appointment.id}
                      onClick={() =>
                        handleDelete(
                          appointment.id
                        )
                      }
                      className="bg-red-600 hover:bg-red-700 text-white px-4 py-2 rounded-lg"
                    >
                      Delete
                    </button>

                  </td>

                </tr>

              ))

            )}

          </tbody>

        </table>

      </div>

    </div>
  );
}

export default AppointmentTable;