const API = "http://127.0.0.1:8000/api/";

async function login() {
  const username = document.getElementById("username").value;
  const password = document.getElementById("password").value;

  try {
    const response = await fetch(API + "token/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ username, password })
    });

    const data = await response.json();

    console.log("LOGIN RESPONSE:", data);

    if (!response.ok) {
      alert(data.detail || "Erro no login");
      return;
    }

    // 🔥 GUARDA TOKEN
    localStorage.setItem("access", data.access);
    localStorage.setItem("refresh", data.refresh);

    // 🔥 IMPORTANTE: buscar role real do backend
    const me = await fetch(API + "users/", {
      headers: {
        "Authorization": "Bearer " + data.access
      }
    });

    const users = await me.json();
    const user = users.find(u => u.username === username);

    localStorage.setItem("role", user.role);

    // 🔀 REDIREÇÃO FINAL
    if (user.role === "admin") {
      window.location.href = "admin.html";
    } else if (user.role === "professor") {
      window.location.href = "professor.html";
    } else {
      window.location.href = "encarregado.html";
    }

  } catch (error) {
    console.error(error);
    alert("Erro de conexão com servidor");
  }
}

function logout() {
  localStorage.clear();
  window.location.href = "login.html";
}