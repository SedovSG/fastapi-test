document.getElementById("search-form").addEventListener("submit", async (e) => {
  e.preventDefault();

  const query = document.getElementById("query").value.trim();
  const resultsDiv = document.getElementById("results");
  resultsDiv.innerHTML = "<p>⏳ Загрузка...</p>";

  try {
    // GET-запрос к нашему FastAPI маршруту
    const response = await fetch(`/api/search?q=${encodeURIComponent(query)}`);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);

    const data = await response.json();
    resultsDiv.innerHTML = "";

    if (data.count === 0) {
      resultsDiv.innerHTML = "<p>🔍 Ничего не найдено.</p>";
      return;
    }

    data.items.forEach((item) => {
      const el = document.createElement("div");
      el.className = "result-item";
      el.innerHTML = `
        <h3><a href="${item.url}" target="_blank">${Date(item.date)} - ${item.title}</a></h3>
        <p>${item.snippet}...</p>
      `;
      resultsDiv.appendChild(el);
    });
  } catch (err) {
    resultsDiv.innerHTML = `<p style="color:red">❌ Ошибка: ${err.message}</p>`;
  }
});
