class Bacteria {
    constructor(initialPopulation) {
        this.population = initialPopulation;
        this.sprayPotency = 0.9;
        this.bacteriaPositions = [];
        this.doublingInterval = null;
        this.colors = [];
    }

    initializeBacteriaPositions(canvas) {
        this.bacteriaPositions = [];
        this.colors = [];
        const radius = 10;
        while (this.bacteriaPositions.length < this.population) {
            let x = Math.random() * (canvas.width - 2 * radius) + radius;
            let y = Math.random() * (canvas.height - 2 * radius) + radius;

            if (this.bacteriaPositions.every(pos => Math.hypot(pos.x - x, pos.y - y) >= 2 * radius)) {
                this.bacteriaPositions.push({ x, y });
                this.colors.push(`hsl(${Math.random() * 360}, 100%, 50%)`);
            }
        }
    }

    drawBacteria(context) {
        context.clearRect(0, 0, context.canvas.width, context.canvas.height);
        const radius = 10;
        for (let i = 0; i < this.bacteriaPositions.length; i++) {
            const { x, y } = this.bacteriaPositions[i];
            context.fillStyle = this.colors[i];
            context.beginPath();
            context.arc(x, y, radius, 0, 2 * Math.PI);
            context.fill();
        }
    }

    doublePop(canvas) {
        const newBacteriaCount = this.population;
        const radius = 10;
        for (let i = 0; i < newBacteriaCount; i++) {
            let x = Math.random() * (canvas.width - 2 * radius) + radius;
            let y = Math.random() * (canvas.height - 2 * radius) + radius;

            if (this.bacteriaPositions.every(pos => Math.hypot(pos.x - x, pos.y - y) >= 2 * radius)) {
                this.bacteriaPositions.push({ x, y });
                this.colors.push(`hsl(${Math.random() * 360}, 100%, 50%)`);
            }
        }
        this.population = this.bacteriaPositions.length;
        console.log('The population is at: ' + this.population + ' cells');
    }

    spray(context, x, y) {
        const radius = 50;
        const sprayRadius = 50;
        context.beginPath();
        context.arc(x, y, sprayRadius, 0, 2 * Math.PI);
        context.strokeStyle = 'rgba(255, 0, 0, 0.5)';
        context.lineWidth = 2;
        context.stroke();

        this.bacteriaPositions = this.bacteriaPositions.filter((pos, index) => {
            const distance = Math.hypot(pos.x - x, pos.y - y);
            if (distance <= radius) {
                this.colors.splice(index, 1);
                return false;
            }
            return true;
        });

        this.population = this.bacteriaPositions.length;
        console.log(this.population + ' bacteria remaining.');
    }

    stopDoubling() {
        if (this.doublingInterval) {
            clearInterval(this.doublingInterval);
            this.doublingInterval = null;
            console.log("Doubling stopped.");
        }
    }

    startDoubling(canvas) {
        if (!this.doublingInterval) {
            this.doublingInterval = setInterval(() => {
                this.doublePop(canvas);
                this.drawBacteria(canvas.getContext('2d'));
            }, 3000);
            console.log("Doubling started.");
        }
    }
}

const canvas = document.getElementById('petriDishCanvas');
canvas.width = 800;
canvas.height = 600;
const context = canvas.getContext('2d');

let petriDish = new Bacteria(10);
petriDish.initializeBacteriaPositions(canvas);
petriDish.drawBacteria(context);

document.getElementById('sprayButton').addEventListener('click', (event) => {
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    petriDish.spray(context, x, y);
    petriDish.drawBacteria(context);
});

document.getElementById('stopDoublingButton').addEventListener('click', () => petriDish.stopDoubling());

petriDish.startDoubling(canvas);

// let doublingInterval = setInterval(() => {
//     petriDish.doublePop();


//     if (petriDish.population > 1000) {
//         clearInterval(doublingInterval);
//     }
// }, 3000);


// let sprayingInterval = setInterval(() => {
//     petriDish.spray();


//     if (petriDish.population < 10) {
//         clearInterval(sprayingInterval);
//     }
// }, 9000);