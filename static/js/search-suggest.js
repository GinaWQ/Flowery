// Підказки для пошуку (F1). Файл учасника A.
const searchInput = document.getElementById('q');
const suggestBox = document.getElementById('suggest');
let allProducts = [];

// Один запит до API при завантаженні сторінки
fetch('/api/v1/products')
    .then((r) => r.json())
    .then((data) => { allProducts = Array.isArray(data) ? data : (data.products || []); })
    .catch(() => { /* без підказок пошук працює через кнопку */ });

searchInput.addEventListener('input', () => {
    const q = searchInput.value.trim().toLowerCase();
    suggestBox.innerHTML = '';
   if (q.length < 2) {
    suggestBox.classList.add('hidden');
    searchInput.setAttribute('aria-expanded', 'false');
    return;
   }

    const matches = allProducts
    .filter((p) => (p.name || '').toLowerCase().includes(q)
        || (p.description || '').toLowerCase().includes(q))
    .slice(0, 5);

if (matches.length === 0) {
    suggestBox.classList.add('hidden');
    searchInput.setAttribute('aria-expanded', 'false');
    return;
}

suggestBox.classList.remove('hidden');

matches.forEach((p) => {
    const li = document.createElement('li');
    li.className = 'px-3 py-2 hover:bg-pink-50 cursor-pointer';
    li.setAttribute('role', 'option');
    li.textContent = `${p.emoji || ''} ${p.name || ''}`.trim();
    li.addEventListener('click', () => {
        searchInput.value = p.name || '';
        suggestBox.innerHTML = '';
        suggestBox.classList.add('hidden');
        searchInput.setAttribute('aria-expanded', 'false');
    });
    suggestBox.appendChild(li);
});

searchInput.setAttribute('aria-expanded', 'true');
});