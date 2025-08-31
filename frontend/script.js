const API_URL = "http://127.0.0.1:5000/api/funcionarios";

async function carregarFuncionarios() {
  const resp = await fetch(API_URL + "/");
  const data = await resp.json();
  const tabela = document.getElementById("tabela-funcionarios");
  tabela.innerHTML = "";
  data.forEach(f => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${f.id}</td>
      <td>${f.nome}</td>
      <td>${f.email}</td>
      <td>${f.matricula}</td>
      <td>${f.is_admin ? "Sim" : "Não"}</td>
      <td><button class="delete" onclick="deletarFuncionario(${f.id})">Excluir</button></td>
    `;
    tabela.appendChild(tr);
  });
}

async function cadastrarFuncionario(event) {
  event.preventDefault();
  const form = event.target;
  const dados = {
    nome: form.nome.value,
    email: form.email.value,
    matricula: form.matricula.value,
    senha: form.senha.value,
    is_admin: form.is_admin.checked
  };

  await fetch(API_URL + "/", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(dados)
  });

  form.reset();
  carregarFuncionarios();
}

async function deletarFuncionario(id) {
  await fetch(API_URL + "/" + id, { method: "DELETE" });
  carregarFuncionarios();
}

document.getElementById("form-funcionario").addEventListener("submit", cadastrarFuncionario);

carregarFuncionarios();
