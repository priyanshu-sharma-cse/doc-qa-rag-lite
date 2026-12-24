import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "src"))
from raglite import RagLite, chunk_text

class TestRagLite(unittest.TestCase):
    def test_chunking(self):
        self.assertTrue(chunk_text("one two three", size=2, overlap=0))
    def test_answer_has_citation(self):
        rag = RagLite()
        rag.add_document("a.txt", "The fee deadline is 31 December for all students.")
        self.assertIn("[a.txt:0]", rag.answer("fee deadline"))
    def test_unknown_question(self):
        rag = RagLite()
        rag.add_document("a.txt", "The library opens at 9 am.")
        self.assertIn("don't know", rag.answer("quantum chromodynamics"))

if __name__ == "__main__":
    unittest.main()
