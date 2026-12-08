import sys, pathlib
notes = pathlib.Path("data/sample/notes.txt").read_text()
prompt = pathlib.Path("prompt.txt").read_text()
print(prompt + notes + "\nQuestion: " + sys.argv[1])
