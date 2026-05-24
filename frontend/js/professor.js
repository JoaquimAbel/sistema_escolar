const API = "http://127.0.0.1:8000/api/";
const token = localStorage.getItem("access");
console.log("TOKEN:", token);

// 🔐 proteção
if (!token) {
  window.location.href = "../login.html";
}

// 🎯 elementos
const alunoSelect = document.getElementById("alunoSelect");
const disciplinaSelect = document.getElementById("disciplinaSelect");
const notaInput = document.getElementById("notaInput");
const msg = document.getElementById("msg");


function showSection(section) {

  const notas = document.getElementById("notas");
  const avisos = document.getElementById("avisos");

  if (!notas || !avisos) return;

  if (section === "notas") {
    notas.style.display = "block";
    avisos.style.display = "none";
  }

  if (section === "avisos") {
    notas.style.display = "none";
    avisos.style.display = "block";
  }
}


async function enviarAvisos() {

  const encarregado = document.getElementById("encarregadoSelect").value;
  const mensagem = document.getElementById("mensagemInput").value;
  const msg = document.getElementById("msgAviso");

  if (!encarregado || !mensagem) {
    msg.innerText = "❌ Preencha todos os campos";
    return;
  }

  try {

    const response = await fetch(API + "avisos-professor/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
      },

      body: JSON.stringify({
        encarregado: Number(encarregado),
        mensagem: mensagem
      })

    });

    const data = await response.json();

    console.log("RESPOSTA:", data);

    if (response.ok) {

      msg.innerText = "✅ Aviso enviado com sucesso";

      document.getElementById("mensagemInput").value = "";

    } else {

      msg.innerText = "❌ Erro ao enviar aviso";

      console.log(data);

    }

  } catch (error) {

    console.error(error);

    msg.innerText = "❌ Erro de conexão";

  }

}


// 🔄 carregar alunos e disciplinas
async function loadData() {
  try {
    console.log("🔄 a carregar dados...");

    const [alunosRes, disciplinasRes] = await Promise.all([
      fetch(API + "alunos/", {
        headers: { Authorization: "Bearer " + token }
      }),
      fetch(API + "disciplinas/", {
        headers: { Authorization: "Bearer " + token }
      })
    ]);

    if (!alunosRes.ok || !disciplinasRes.ok) {
      throw new Error("Erro ao carregar API");
    }

    const alunos = await alunosRes.json();
    const disciplinas = await disciplinasRes.json();

    console.log("📦 alunos:", alunos);
    console.log("📦 disciplinas:", disciplinas);

    // limpar selects
    alunoSelect.innerHTML = "<option>Selecione aluno</option>";
    disciplinaSelect.innerHTML = "<option>Selecione disciplina</option>";

    // alunos
    alunos.forEach(a => {
      alunoSelect.innerHTML += `
        <option value="${a.id}">
          ${a.nome} (${a.curso_nome})
        </option>
      `;
    });

    // disciplinas
    disciplinas.forEach(d => {
      disciplinaSelect.innerHTML += `
        <option value="${d.id}">
          ${d.nome} (${d.curso_nome || "Sem curso"})
        </option>
      `;
    });

  } catch (error) {
    console.error(error);
    msg.innerText = "❌ Erro ao carregar dados";
  }
}

// 📝 lançar nota
async function lancarNota() {
  const aluno = alunoSelect.value;
  const disciplina = disciplinaSelect.value;
  const valor = notaInput.value;
  const msg = document.getElementById("msgNota");

  if (!aluno || !disciplina || !valor) {
    msg.innerText = "❌ Preencha todos os campos";
    return;
  }

  try {
    const response = await fetch(API + "notas-professor/", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Authorization": "Bearer " + token
      },
      body: JSON.stringify({
        aluno: Number(aluno),
        disciplina: Number(disciplina),
        valor: Number(valor)
      })
    });

    const data = await response.json();

    if (response.ok) {
      msg.innerText = "✅ Nota lançada com sucesso!";
      notaInput.value = "";
    } else {
      console.log("❌ erro backend:", data);
      msg.innerText = data?.detail || "❌ Erro ao lançar nota";
    }

  } catch (error) {
    console.error(error);
    msg.innerText = "❌ Erro de conexão com servidor";
  }
}

async function carregarEncarregados() {

  try {

    const response = await fetch(API + "users/", {
      headers: {
        "Authorization": "Bearer " + token
      }
    });

    const data = await response.json();

    console.log("ENCARREGADOS:", data);

    const select = document.getElementById("encarregadoSelect");

    select.innerHTML = "";

    if (!Array.isArray(data)) {
      select.innerHTML = "<option>Erro ao carregar</option>";
      return;
    }

    data.forEach(u => {

      if (u.role === "encarregado") {

        select.innerHTML += `
          <option value="${u.id}">
            ${u.username}
          </option>
        `;
      }

    });

  } catch (error) {

    console.error(error);

  }
}

// 📢 logout
function logout() {
  localStorage.removeItem("access");
  localStorage.removeItem("refresh");
  window.location.href = "../pages/login.html";
}


// carregar dados
loadData();
carregarEncarregados();
