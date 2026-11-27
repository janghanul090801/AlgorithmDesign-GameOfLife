import json
import sys

for input in sys.stdin:
    job = json.loads(input)

    """
        job 형식
    {
        type: type,
        id: id,
        generation: generation,
        x: x,
        y: y,
        current: current,
        board: {
            width: width,
            height: height,
            cells: [
                [c, e, l, l, s],
                [c, e, l, l, s],
                [c, e, l, l, s]
            ]
        }
    }
    """

    TYPE = job["type"]
    ID = job["id"]
    GENERATION = job["generation"]
    CURRENT = job["current"]

    X = job["x"]
    Y = job["y"]
    BOARD = job["board"]
    WIDTH = BOARD["width"]
    HEIGHT = BOARD["height"]
    CELLS = BOARD["cells"]

    near_count = 0
    for pos_x in range(X - 1, X + 2):
        for pos_y in range(Y - 1, Y + 2):
            if pos_x == X and pos_y == Y:
                continue
            if 0 <= pos_x < WIDTH and 0 <= pos_y < HEIGHT:
                if CELLS[pos_y][pos_x]:
                    near_count += 1

    if near_count == 2 and CURRENT:  # 생존
        isAlive = True
    elif near_count == 3:  # 생존 / 탄생
        isAlive = True
    else:  # 사망
        isAlive = False

    result = {
        "type": "result",
        "job_id": ID,
        "generation": GENERATION,
        "x": X,
        "y": Y,
        "alive": isAlive,
    }

    print(json.dumps(result), flush=True)
