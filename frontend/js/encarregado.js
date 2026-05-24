const API = "http://127.0.0.1:8000/api/";
const token = localStorage.getItem("access");

// 🔐 Proteção
if (!token) window.location.href = "../pages/login.html";

// 🔀 Alternar abas
function showSection(section) {
  const notas = document.getElementById("notas");
  const avisos = document.getElementById("avisos");
  const propinas = document.getElementById("propinas");

  notas.style.display = "none";
  avisos.style.display = "none";
  propinas.style.display = "none";

  if (section === "notas") notas.style.display = "block";
  if (section === "avisos") avisos.style.display = "block";
  if (section === "propinas") propinas.style.display = "block";
}

// 🚪 Logout
function logout() {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
  window.location.href = "../pages/login.html";
}

async function carregarNotas() {
  try {
    const res = await fetch(API + "notas/", {
      headers: { "Authorization": "Bearer " + token }
    });

    if (!res.ok) throw new Error("Erro ao carregar notas");

    const data = await res.json();
    const tbody = document.querySelector("#notasTable tbody");
    tbody.innerHTML = "";

    if (!data.length) {
      tbody.innerHTML = "<tr><td colspan='3'>Nenhuma nota encontrada</td></tr>";
      return;
    }

    data.forEach(n => {
      tbody.innerHTML += `
        <tr>
          <td>${n.aluno_nome}</td>
          <td>${n.disciplina_nome}</td>
          <td>${n.valor}</td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    const tbody = document.querySelector("#notasTable tbody");
    tbody.innerHTML = "<tr><td colspan='3'>Erro ao carregar notas</td></tr>";
  }
}

async function carregarAvisos() {
  try {
    const res = await fetch(API + "avisos/", {
      headers: { "Authorization": "Bearer " + token }
    });

    if (!res.ok) throw new Error("Erro ao carregar avisos");

    const data = await res.json();
    const tbody = document.querySelector("#avisosTable tbody");
    tbody.innerHTML = "";

    if (!data.length) {
      tbody.innerHTML = "<tr><td colspan='3'>Nenhum aviso encontrado</td></tr>";
      return;
    }

    data.forEach(a => {
      tbody.innerHTML += `
        <tr>
          <td>${a.professor_nome}</td>
          <td>${a.mensagem}</td>
          <td>${a.data}</td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    const tbody = document.querySelector("#avisosTable tbody");
    tbody.innerHTML = "<tr><td colspan='3'>Erro ao carregar avisos</td></tr>";
  }
}

async function carregarPropinas() {
  try {
    const res = await fetch(API + "propinas/", {
      headers: { "Authorization": "Bearer " + token }
    });

    if (!res.ok) throw new Error("Erro ao carregar propinas");

    const data = await res.json();

    const tbody = document.querySelector("#propinasTable tbody");
    tbody.innerHTML = "";

    if (!data.length) {
      tbody.innerHTML = "<tr><td colspan='4'>Nenhuma propina encontrada</td></tr>";
      return;
    }

    data.forEach(p => {
      tbody.innerHTML += `
        <tr>
          <td>${p.mes}</td>
          <td>${p.valor}</td>
          <td>${p.data_pagamento}</td>
          <td>${p.status}</td>
        </tr>
      `;
    });

  } catch (err) {
    console.error(err);
    const tbody = document.querySelector("#propinasTable tbody");
    tbody.innerHTML = "<tr><td colspan='4'>Erro ao carregar propinas</td></tr>";
  }
}

// chamada inicial
carregarPropinas();
carregarNotas();
carregarAvisos();