const API_URL = "http://127.0.0.1:8000/api/lotes/";

const form = document.getElementById("loteForm");
const resultado = document.getElementById("resultado");

form.addEventListener("submit", async (e) => {
    e.preventDefault();

    const data = {
        producto: document.getElementById("producto").value,
        origen: document.getElementById("origen").value,
        fecha_cosecha: document.getElementById("fecha").value
    };

    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });

        const result = await response.json();
        resultado.textContent = JSON.stringify(result, null, 2);

        form.reset();

    } catch (error) {
        resultado.textContent = "Error al conectar con el servidor";
    }
});
