const readline = require("node:readline");

const rl = readline.createInterface({
  input: process.stdin,
  crlfDelay: Infinity
});


rl.on("line", (line) => {
  const job = JSON.parse(line);

  const id = job.id;
  const generation = job.generation;
  const x = job.x;
  const y = job.y;
  const current = job.current;

  const width = job.board.width;
  const height = job.board.height;
  const cells = job.board.cells;

  let count = 0;

  for (let dy = -1; dy <= 1; dy++) {
    for (let dx = -1; dx <= 1; dx++) {
      if (dx === 0 && dy === 0)
        continue;

      const nx = x + dx;
      const ny = y + dy;

      if (nx < 0 || nx >= width || ny < 0 || ny >= height)
        continue;

      if (cells[ny][nx])
        count++;
    }
  }

  const alive = count === 3 || (current && count === 2);

  const result = {
    type: "cell_result",
    job_id: id,
    generation: generation,
    x: x,
    y: y,
    alive: alive
  };

  console.log(JSON.stringify(result));
});

