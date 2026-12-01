# main.umm을 실행하기 위한 파이썬
from ummlang_python import Umjunsik

f = None
code = ""
try:
    f = open("main.umm", "r", encoding="UTF8")
    code = f.read()

    interpreter = Umjunsik()
    interpreter.compile(code)
except Exception as e:
    raise
finally:
    if f is not None:
        f.close()
