const BASE_URL = "http://127.0.0.1:8000";

export async function sendMessage(sessionId, message) {
  const response = await fetch(`${BASE_URL}/chat`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      session_id: sessionId,
      message,
    }),
  });

  if (!response.ok) {
    throw new Error("Server error");
  }

  return await response.json();
}

export async function login(username, password) {
  const response = await fetch(
    `${BASE_URL}/auth/login?username=${username}&password=${password}`,
    {
      method: "POST",
    }
  );

  if (!response.ok) {
    throw new Error("Login failed");
  }

  return await response.json();
}

export async function getDashboard(token) {
  const response = await fetch(`${BASE_URL}/admin/dashboard`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  return await response.json();
}

export async function getAppointments(token) {
  const response = await fetch(`${BASE_URL}/admin/appointments`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  return await response.json();
}

export async function updateAppointmentStatus(
  token,
  id,
  status
) {
  const response = await fetch(
    `${BASE_URL}/admin/appointments/${id}`,
    {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({
        status,
      }),
    }
  );

  return await response.json();
}

export async function deleteAppointment(
  token,
  id
) {
  const response = await fetch(
    `${BASE_URL}/admin/appointments/${id}`,
    {
      method: "DELETE",
      headers: {
        Authorization: `Bearer ${token}`,
      },
    }
  );

  return await response.json();
}