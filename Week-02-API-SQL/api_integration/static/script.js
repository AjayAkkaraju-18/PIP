const API = "/api/vegetables";

const cardsEl = document.getElementById("cards");
const emptyEl = document.getElementById("empty");
const modal = document.getElementById("modal");
const form = document.getElementById("vegForm");
const formTitle = document.getElementById("formTitle");

const fields = ["name", "emoji", "price", "unit", "stock", "description"];

// READ: load all cards
async function loadVegetables() {
  const res = await fetch(API);
  const vegetables = await res.json();

  cardsEl.innerHTML = "";
  emptyEl.classList.toggle("hidden", vegetables.length > 0);

  vegetables.forEach((veg) => {
    const card = document.createElement("div");
    card.className = "card";
    card.innerHTML = `
      <div class="emoji"></div>
      <h3></h3>
      <p class="price"></p>
      <p class="desc"></p>
      <p class="stock"></p>
      <div class="card-actions">
        <button class="btn btn-edit">Edit</button>
        <button class="btn btn-delete">Delete</button>
      </div>
    `;
    // textContent keeps user-entered text safe from HTML injection
    card.querySelector(".emoji").textContent = veg.emoji;
    card.querySelector("h3").textContent = veg.name;
    card.querySelector(".price").textContent = `₹${veg.price} / ${veg.unit}`;
    card.querySelector(".desc").textContent = veg.description;
    card.querySelector(".stock").textContent = `In stock: ${veg.stock}`;

    card.querySelector(".btn-edit").onclick = () => openForm(veg);
    card.querySelector(".btn-delete").onclick = () => deleteVegetable(veg);

    cardsEl.appendChild(card);
  });
}

// Open form for Add (no veg) or Edit (with veg)
function openForm(veg = null) {
  form.reset();
  document.getElementById("vegId").value = veg ? veg.id : "";
  formTitle.textContent = veg ? "Edit Vegetable" : "Add Vegetable";

  if (veg) {
    fields.forEach((f) => (document.getElementById(f).value = veg[f]));
  }
  modal.classList.remove("hidden");
}

function closeForm() {
  modal.classList.add("hidden");
}

// CREATE / UPDATE
form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const id = document.getElementById("vegId").value;
  const data = {
    name: document.getElementById("name").value.trim(),
    emoji: document.getElementById("emoji").value.trim() || "🥕",
    price: parseFloat(document.getElementById("price").value),
    unit: document.getElementById("unit").value.trim() || "kg",
    stock: parseInt(document.getElementById("stock").value) || 0,
    description: document.getElementById("description").value.trim(),
  };

  const res = await fetch(id ? `${API}/${id}` : API, {
    method: id ? "PUT" : "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });

  if (!res.ok) {
    alert("Could not save. Please check the values.");
    return;
  }

  closeForm();
  loadVegetables();
});

// DELETE
async function deleteVegetable(veg) {
  if (!confirm(`Delete ${veg.name}?`)) return;
  await fetch(`${API}/${veg.id}`, { method: "DELETE" });
  loadVegetables();
}

document.getElementById("addBtn").onclick = () => openForm();
document.getElementById("cancelBtn").onclick = closeForm;
modal.addEventListener("click", (e) => {
  if (e.target === modal) closeForm();
});

loadVegetables();
