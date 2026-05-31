
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const eventList = document.getElementById('eventList');

    let debounceTimer;

    searchInput.addEventListener('input', (e) => {
        clearTimeout(debounceTimer);
        const query = e.target.value;

        debounceTimer = setTimeout(() => {
            fetch(`/search?q=${encodeURIComponent(query)}`)
                .then(response => response.text())
                .then(html => {
                    eventList.innerHTML = html;
                })
                .catch(error => console.error('Error fetching search results:', error));
        }, 300);
    });
});
