from _typeshed import IdentityFunction
import json
import sys
import io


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
    ID = job["ID"]
    GENERATION = job["generation"]
    CURRENT = job["current"]

    X = job["x"]
    Y = job["y"]
    BOARD = job["board"]
    CELLS = BOARD["cells"]

    near_count = 0

    for pos_x in range(X - 1, X + 2):
        for pos_y in range(Y - 1, Y + 2):
            try:
                if CELLS[pos_x, pos_y] == True:
                    near_count += 1
            except:
                pass

    result = {
        "type": TYPE,
        "job_id": ID,
        "generation": GENERATION,
        "x": X,
        "y": Y,
        "alive": isAlive,
    }

    print(result, flush=True)
