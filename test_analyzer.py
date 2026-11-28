import unittest
from analyzer import BoxLogAnalyzer

class TestBoxLogAnalyzer(unittest.TestCase):
    def test_analyzer(self):
        sample = "[INFO] System start\n[ERROR] Connection failed\n[WARNING] Low memory\n[DEBUG] Ping"
        analyzer = BoxLogAnalyzer(sample)
        res = analyzer.parse()
        self.assertEqual(res["total_lines"], 4)
        self.assertEqual(res["level_counts"]["ERROR"], 1)
        self.assertEqual(res["level_counts"]["INFO"], 1)

if __name__ == "__main__":
    unittest.main()
