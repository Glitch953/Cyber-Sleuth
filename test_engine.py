import unittest

from engine import Game


class TestGame(unittest.TestCase):
    def setUp(self):
        self.g = Game()

    def test_full_solution(self):
        for line in ["ls -a", "cat .trash/draft.txt", "unlock Biscuit2021",
                     "cd private", "cat door_log.txt"]:
            self.g.run(line)
        self.assertIn("CASE CLOSED", self.g.run("accuse Lina"))
        self.assertTrue(self.g.over)

    def test_locked(self):
        self.assertIn("locked", self.g.run("cd private"))
        self.assertEqual(self.g.run("cat private/door_log.txt"), "locked")
        self.assertNotIn("vault", self.g.run("grep LINA"))

    def test_hidden_folder(self):
        self.assertNotIn(".trash", self.g.run("ls"))
        self.assertIn(".trash", self.g.run("ls -a"))

    def test_no_guessing(self):
        self.assertIn("no proof", self.g.run("accuse lina"))

    def test_penalties(self):
        self.g.run("hint")
        self.g.run("unlock biscuit2021")
        self.g.run("cat private/door_log.txt")
        self.g.run("accuse omar")
        self.assertEqual(self.g.score(), 65)

    def test_bad_input(self):
        for line in ["", "dance", "cat", "cd nowhere", "grep", "accuse bob"]:
            with self.subTest(line=line):
                self.assertIsInstance(self.g.run(line), str)


if __name__ == "__main__":
    unittest.main()
