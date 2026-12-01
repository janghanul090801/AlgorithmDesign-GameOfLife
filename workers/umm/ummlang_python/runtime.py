import sys
import json  # 추가


class Umjunsik:
    def __init__(self):
        self.data = [0] * 256
        # 죄송해요 데이터 추가할게요
        self.output_data: dict[str, str | int | None | bool] = {
            "type": None,
            "job_id": None,
            "generation": None,
            "x": None,
            "y": None,
            "alive": None,
        }

    def toNumber(self, code):
        # 배열 연산 추가
        if "[" in code:
            # code = 어어어어[어어, 어어어].,.,
            # pos = 어어, 어어어].,.,
            # x = 어어
            # y =  어어어].,.,
            array, pos = code.split("[")
            array = self.data[array.count("어") - 1]
            x, y = pos.split(",")
            x = x.count("어") - 1
            y, tail = y.split("]")
            y = y.count("어") - 1
            tail = tail.count(".") - tail.count(",")
            return array[self.data[x], self.data[y]] + tail

        # 수정 끝!
        tokens = code.split(" ")
        result = 1
        for token in tokens:
            num = (
                (self.data[token.count("어") - 1] if token.count("어") else 0)
                + token.count(".")
                - token.count(",")
            )
            result *= num
        return result

    @staticmethod
    def type(code):
        if "동탄" in code:
            return "IF"
        if "준" in code:
            return "MOVE"
        if "화이팅!" in code:
            return "END"
        if "식" in code and "?" in code:
            return "INPUT"
        if "식" in code and "!" in code:
            return "PRINT"
        # 출력용
        if "식" in code and "ㄱ" in code:
            return "OUTPUT"
        if "식" in code and "ㅋ" in code:
            return "PRINTASCII"
        if "엄" in code:
            return "DEF"

    def compileLine(self, code):
        if code == "":
            return None
        TYPE = self.type(code)

        if TYPE == "DEF":
            var, cmd = code.split("엄")
            self.data[var.count("어")] = self.toNumber(cmd)
        elif TYPE == "END":
            print(self.toNumber(code.split("화이팅!")[1]), end="")
            sys.exit()

        # 출력용 추가
        elif TYPE == "OUTPUT":
            # print(self.toNumber(code[1:-1]), end="")
            self.output_data["alive"] = bool(self.toNumber(code[1:-1]))
            print(json.dumps(self.output_data), flush=True)

        elif TYPE == "INPUT":
            # self.data[code.replace('식?', '').count('어')] = int(input())
            # 죄송해요 수정좀할게요.
            job = None
            try:
                job = json.loads(input())
            except EOFError:
                # 먼가 안전하게 끝낼 방법을 찾아야댐
                return -1
            self.output_data["type"] = job["type"]
            self.output_data["job_id"] = job["id"]
            self.output_data["generation"] = job["generation"]
            self.output_data["x"] = job["x"]
            self.output_data["y"] = job["y"]

            self.data[0] = 1 if job["current"] else 0  # True/False -> int(0/1)
            self.data[1] = job["x"]
            self.data[2] = job["y"]
            self.data[3] = job["board"]["cells"]  # 맵 이차 배열
            self.data[4] = job["board"]["width"]
            self.data[5] = job["board"]["height"]

        elif TYPE == "PRINT":
            print(self.toNumber(code[1:-1]), end="")
        elif TYPE == "PRINTASCII":
            value = self.toNumber(code[1:-1])
            print(chr(value) if value else "\n", end="")
        elif TYPE == "IF":
            cond, cmd = code.replace("동탄", "").split("?")
            if self.toNumber(cond) == 0:
                return cmd
        elif TYPE == "MOVE":
            return self.toNumber(code.replace("준", ""))

    def compile(self, code, check=True, errors=100000):
        jun = False
        recode = ""
        spliter = "\n" if "\n" in code else "~"
        code = code.rstrip().split(spliter)
        if check and (
            code[0].replace(" ", "") != "어떻게"
            or code[-1] != "이 사람이름이냐ㅋㅋ"
            or not code[0].startswith("어떻게")
        ):
            raise SyntaxError("어떻게 이게 엄랭이냐!")
        index = 0
        error = 0
        while index < len(code):
            errorline = index
            c = code[index].strip()
            res = self.compileLine(c)
            if jun:
                jun = False
                code[index] = recode
            if isinstance(res, int):
                index = res - 2
            if isinstance(res, str):
                recode = code[index]
                code[index] = res
                index -= 1
                jun = True

            index += 1
            error += 1
            if error == errors:
                raise RecursionError(
                    str(errorline + 1) + "번째 줄에서 무한 루프가 감지되었습니다."
                )

    def compilePath(self, path):
        with open(path) as file:
            code = "".join(file.readlines())
            self.compile(code)

