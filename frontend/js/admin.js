const API = "http://127.0.0.1:8000/api/";
const token = localStorage.getItem("access");

// 🔐 proteção de página
if (!token) {
  window.location.href = "login.html";
}

async function loadDashboardAdmin() {
  const token = localStorage.getItem("access");

  const resUsers = await fetch(API + "users/", {
    headers: { Authorization: "Bearer " + token }
  });
  const users = await resUsers.json();

  const alunos = users.filter(u => u.role === "aluno");
  const professores = users.filter(u => u.role === "professor");

  document.getElementById("totalAlunos").innerText = alunos.length;
  document.getElementById("totalProfessores").innerText = professores.length;
}

// 🔄 carregar dados
async function loadData() {
  const alunosRes = await fetch(API + "alunos/", {
    headers: { Authorization: "Bearer " + token }
  });

  const usersRes = await fetch(API + "users/", {
    headers: { Authorization: "Bearer " + token }
  });

  const alunos = await alunosRes.json();
  const users = await usersRes.json();

  document.getElementById("totalAlunos").innerText = alunos.length;

  const professores = users.filter(u => u.role === "professor");
  document.getElementById("totalProfessores").innerText = professores.length;

  const table = document.getElementById("alunosTable");
  table.innerHTML = "";

  alunos.forEach(a => {
    //a.user?.username
    table.innerHTML += `
      <tr> 
        <td>${a.username}</td>
        <td>
          <button onclick="deleteAluno(${a.id})">Excluir</button>
        </td>
      </tr>
    `;
  });
}

// 🗑️ deletar
async function deleteAluno(id) {
  await fetch(API + "alunos/" + id + "/", {
    method: "DELETE",
    headers: { Authorization: "Bearer " + token }
  });

  loadData();
}

// ➕ criar aluno
async function createAluno() {
  const username = document.getElementById("newUsername").value;

  // criar user
  const userRes = await fetch(API + "users/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + token
    },
    body: JSON.stringify({
      username,
      password: "123456",
      role: "aluno"
    })
  });

  const user = await userRes.json();

  // criar aluno
  await fetch(API + "alunos/", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: "Bearer " + token
    },
    body: JSON.stringify({
      user: user.id
    })
  });

  closeModal();
  loadData();
}

// 🔲 modal
function openModal() {
  document.getElementById("modal").style.display = "block";
}

function closeModal() {
  document.getElementById("modal").style.display = "none";
}

// 🔁 navegação
function showSection(section) {
  document.getElementById("dashboard").style.display = "none";
  document.getElementById("alunos").style.display = "none";

  document.getElementById(section).style.display = "block";
}

// 🚪 logout
function logout() {
  localStorage.clear();
  window.location.href = "login.html";
}

loadData();