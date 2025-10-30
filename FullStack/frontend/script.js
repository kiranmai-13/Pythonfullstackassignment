const API = "http://127.0.0.1:5000";

async function addNote() {
  const title = document.getElementById("title").value;
  const content = document.getElementById("content").value;
  if (!title || !content) {
    alert("Please enter both title and content.");
    return;
  }
  await fetch(`${API}/notes`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({title, content})
  });
  document.getElementById("title").value = "";
  document.getElementById("content").value = "";
  loadNotes();
}

async function loadNotes() {
  const res = await fetch(`${API}/notes`);
  const notes = await res.json();
  const list = document.getElementById("notesList");
  list.innerHTML = "";
  notes.forEach(note => {
    const li = document.createElement("li");
    li.innerHTML = `<b>${note.title}</b>: ${note.content}`;
    list.appendChild(li);
  });
}

async function searchNote() {
  const query = document.getElementById("search").value;
  if (!query) return alert("Enter something to search!");
  const res = await fetch(`${API}/search`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({query})
  });
  const result = await res.json();
  alert(result.title ? `Best match:\n${result.title}\n\n${result.content}` : result.message);
}

loadNotes();
