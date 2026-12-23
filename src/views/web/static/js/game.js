let type = "";

let tileX = 0;
let tileY = 0;

const aiCheckbox = document.querySelector('.ai-checkbox');
let ai_strat = "easy";

const tileSize = 500 / 15;

const typeToImage = {
    "BasicWall": "wall",
    "ReinforcedWall": "wall",
    "FireTrap": "fire",
    "PoisonTrap": "poison",
    "Treasure": "tresor",
    "ArrowGenerator": "arbalette", 
    "ArrowMovingTrap": "fleche",  
    "CatEnemy": "cat", 
    "ZombieCatEnemy": "zombie",
    "FireCatEnemy": "fireman",
};


const gridData = [
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"],
    ["nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing","nothing"]
];


const tileImages = {
    fire: "../static/images/fire.png",
    wall: "../static/images/wall.png",
    poison: "../static/images/poison.png",
    nothing: "../static/images/nothing.png",
    tresor: "../static/images/tresor.png",
    cat: "../static/images/head_cat.png",
    catfire: "../static/images/catFireState.png",
    catpoison: "../static/images/CatPoisonedState.png",
    fireman: "../static/images/head_fireman.png",
    firemanpoison: "../static/images/firecatPoisonedState.png",
    zombie: "../static/images/head_zombie.png",
    zombiefire: "../static/images/zombieBurntState.png",
    brokenwall: "../static/images/broken_wall.png",
    arbalette: "../static/images/arbalette.png",
    fleche: "../static/images/fleche.png",
    spawner: "../static/images/grotte.png",
    brokenwall: "../static/images/broken_wall.png"

};

const grid = document.getElementById("grid");
for (let row = 0; row < 15; row++) {
    for (let col = 0; col < 15; col++) {
        const cell = document.createElement("div");
        cell.classList.add("cell");

        // Structure (mur, piège, trésor…)
        const type = gridData[row][col];
        cell.style.backgroundImage = `url(${tileImages[type]})`;

        // Couche ennemis
        const enemyLayer = document.createElement("div");
        enemyLayer.classList.add("enemy-layer");
        cell.appendChild(enemyLayer);

        grid.appendChild(cell);
    }
}


function updateGlow() {
    const fireBtn = document.querySelector(".fire-card-button");
    const poisonBtn = document.querySelector(".poison-card-button");
    const wallBtn = document.querySelector(".wall-card-button");
    const ReinforcedWallBtn = document.querySelector(".reinforced-wall-card-button");
    const ArbaletteBtn = document.querySelector(".arbalette-card-button");

    fireBtn.classList.toggle("glow", type === "FireTrap");
    poisonBtn.classList.toggle("glow", type === "PoisonTrap");
    wallBtn.classList.toggle("glow", type === "BasicWall");
    ReinforcedWallBtn.classList.toggle("glow", type === "ReinforcedWall");
    ArbaletteBtn.classList.toggle("glow", type === "ArrowGenerator");
}

document.querySelector(".fire-card-button").addEventListener("click", () => {
    type = "FireTrap";
    updateGlow();
});
document.querySelector(".wall-card-button").addEventListener("click", () => {
    type = "BasicWall";
    updateGlow();
});
document.querySelector(".tresor-card-button").addEventListener("click", () => {
    type = "Treasure";
    updateGlow();
});
document.querySelector(".poison-card-button").addEventListener("click", () => {
    type = "PoisonTrap";
    updateGlow();
});
document.querySelector(".arbalette-card-button").onclick = () => {
    type = "ArrowGenerator";
    updateGlow();
};
document.querySelector(".reinforced-wall-card-button").onclick = () => {
    type = "ReinforcedWall";
    updateGlow();
};


function sendPlacement(x, y, type) {
    fetch("/place-structure", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ x, y, type })
    });
}

grid.addEventListener("click", (e) => {
    const rect = grid.getBoundingClientRect();

    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    tileX = Math.floor(x / tileSize);
    tileY = Math.floor(y / tileSize);

    if (!type) {
        console.warn("Aucun type sélectionné");
        return;
    }

    sendPlacement(tileX, tileY, type);
});


function sendStartWave() {
    fetch("/start-wave", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({})
    });
}

function sendStrategy(ai_strat) {
    fetch("/strategy", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ strategy: ai_strat })
    });
}
document.querySelector(".play-button").addEventListener("click", () => {
    sendStrategy(ai_strat);
    sendStartWave();

    // 🔒 Désactive shop + board
    document.querySelector(".shop-shield").style.display = "block";
    document.querySelector(".board-shield").style.display = "block";
});




aiCheckbox.addEventListener("change", () => {
    ai_strat = aiCheckbox.checked ? "hard" : "easy";
});

function sendRemove(x, y) {
    fetch("/remove-structure", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ x, y })
    });
}
document.querySelector(".remove-button").addEventListener("click", () => {
    sendRemove(tileX, tileY);
});

function sendRepair(x, y) {
    fetch("/repair-structure", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ x, y })
    });
}
document.querySelector(".repair-button").addEventListener("click", () => {
    sendRepair(tileX, tileY);
});

function sendTurn(x, y) {
    fetch("/turn-structure", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ x, y })
    });
}
document.querySelector(".turn-button").addEventListener("click", () => {
    sendTurn(tileX, tileY);
});


function sendSave() {
    fetch("/save", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({})
    })
    .then(res => {
        if (res.ok) {
            showSaveNotification();
        }
    });
}

function showSaveNotification() {
    const notif = document.getElementById("save-notification");
    notif.classList.add("show");

    setTimeout(() => {
        notif.classList.remove("show");
    }, 2000);
}

document.querySelector(".save-button").addEventListener("click", () => {
    sendSave();
});

function refreshGrid() {
    fetch("/grid")
        .then(res => res.json())
        .then(data => {
            const cells = document.querySelectorAll(".cell");

            // Reset
            cells.forEach(cell => {
                cell.style.backgroundImage = `url(${tileImages["nothing"]})`;
                cell.classList.remove("reinforced");
            });

            data.forEach(s => {
                const index = s.y * 15 + s.x;
                const cell = cells[index];
                if (!cell) return;

                let mapped = typeToImage[s.type] || "nothing";

                if (s.type === "ReinforcedWall") {
                    cell.classList.add("reinforced");
                }

                if ((s.type === "BasicWall" || s.type === "ReinforcedWall")
                    && s.hp < s.max_hp) {
                    mapped = "brokenwall";
                }

                cell.style.backgroundImage = `url(${tileImages[mapped]})`;
            });
        });
}




function refreshState() {
    fetch("/state")
        .then(res => res.json())
        .then(data => {
            document.getElementById("wave-display").textContent = "VAGUE " + data.wave;
            document.getElementById("gold-display").textContent = data.gold;

            if (data.costs) {
                document.getElementById("price-wall").textContent = data.costs.BasicWall;
                document.getElementById("price-fire").textContent = data.costs.FireTrap;
                document.getElementById("price-poison").textContent = data.costs.PoisonTrap;
                document.getElementById("price-reinforced").textContent = data.costs.ReinforcedWall;
                document.getElementById("price-arbalette").textContent = data.costs.ArrowGenerator;
            }
        });
}



function refreshEnemies(enemies) {
    const layers = document.querySelectorAll(".enemy-layer");

    layers.forEach(layer => {
        layer.style.backgroundImage = "";
    });

    enemies.forEach(e => {
        const index = e.y * 15 + e.x;
        const layer = layers[index];
        var img = tileImages["nothing"];
        if (e.type == "CatEnemy") {
            if (e.state == "NeutralState") {
                img = tileImages["cat"];
            } else if (e.state == "BurntState") {
                img = tileImages["catfire"];
            } else if (e.state == "PoisonedState") {
                img = tileImages["catpoison"];
            }
        } else if (type == "FireCatEnemy") {
            if (e.state == "NeutralState") {
                img = tileImages["fireman"];
            } else if (e.state == "PoisonedState") {
                img = tileImages["firemanpoison"];
            }
        } else if (type == "ZombieCatEnemy") {
            if (e.state == "NeutralState") {
                img = tileImages["zombie"];
            } else if (e.state == "BurntState") {
                img = tileImages["zombiefire"];
            }
        }
        if (layer) {
            layer.style.backgroundImage = `url(${img})`;
        }
    });
}

function refreshSpawners(spawners) {
    const cells = document.querySelectorAll(".cell");

    // Appliquer les structures renvoyées par le backend
    spawners.forEach(s => {
        const index = s.y * 15 + s.x;
        const cell = cells[index];

        if (cell) {
            const img = tileImages["spawner"];
            cell.style.backgroundImage = `url(${img})`;
        }
    });
}


setInterval(() => {
    fetch("/enemies")
        .then(res => res.json())
        .then(enemies => {
            fetch("/enemy-spawners")
            .then(res => res.json())
            .then(spawners => {
                refreshSpawners(spawners);
                if (enemies.length === 0) {
                    refreshGrid();
                    refreshState();
                }
                refreshEnemies(enemies);
                // 🟢 Si plus d’ennemis → vague terminée → retirer le bouclier
                if (enemies.length === 0) {
                    document.querySelector(".shop-shield").style.display = "none";
                    document.querySelector(".board-shield").style.display = "none";
                }
            });
        });
}, 200);
