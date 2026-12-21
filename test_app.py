import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.schedule({"A":[1,2],"B":[3]}) == [("A",1),("B",3),("A",2)])
        self.assertTrue(app.schedule({"A":[]}) == [])
        self.assertTrue(app.schedule({}) == [])
