import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "src"))
from raglite import RagLite

rag = RagLite()
rag.add_document("college.txt",
    "The semester fee deadline is 31 December. Students can ask the "
    "admission office about instalments. The library opens at 9 am and "
    "closes at 8 pm on working days.")
question = " ".join(sys.argv[1:]) or "What is the semester fee deadline?"
print(rag.answer(question))
