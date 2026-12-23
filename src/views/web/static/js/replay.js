

const saves = JSON.parse(document.getElementById('data-holder').getAttribute('saves'));

let currentPage = 1;
const gamesPerPage = 5;

function updateDisplay() {
    const container = document.getElementById('game-container');
    const pageNum = document.getElementById('page-number');
    
    if (!container) return; // Sécurité si l'élément n'existe pas
    container.innerHTML = '';

    // Utilisation du bon nom de variable : 'saves'
    const start = (currentPage - 1) * gamesPerPage;
    const end = start + gamesPerPage;
    const visibleSaves = saves.slice(start, end);

    visibleSaves.forEach(game => {
        const div = document.createElement('div');
        div.className = 'game-entry';
        div.innerHTML = `
            <div class="stats">
                <span class="label">ID</span><span>#${game.id}</span>
            </div>
            <div class="stats">
                <span class="label">SCORE</span><span>${game.score.toLocaleString()}</span>
            </div>
            <div class="stats">
                <span class="label">WAVE</span><span>${game.wave}</span>
            </div>
            <button class="load-btn" onclick="loadGame(${game.id})">LOAD</button>
        `;
        container.appendChild(div);
    });

    // Mise à jour de la pagination
    pageNum.innerText = `PAGE ${currentPage}`;
    
    const totalPages = Math.ceil(saves.length / gamesPerPage);
    document.getElementById('prevBtn').disabled = (currentPage === 1);
    document.getElementById('nextBtn').disabled = (currentPage >= totalPages);
}

function changePage(dir) {
    currentPage += dir;
    updateDisplay();
}

function loadGame(id) {
    console.log("Chargement de la partie :", id);

    // Envoi de la requête au serveur pour charger la partie
    fetch("/load-game", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ game_id: id })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Erreur lors du chargement");
        }
        return response.json();
    })
    .then(() => {
        // Redirection vers la page du jeu
        window.location.href = "/game";
    })
    .catch(err => {
        console.error(err);
        alert("Impossible de charger la sauvegarde");
    });
}


// Initialisation
updateDisplay();