import unittest
import numpy as np
import pandas as pd
from spatial import align_spots


class WorkflowTests(unittest.TestCase):
    def test_spatial_alignment_is_exact(self):
        expr = pd.DataFrame({"g": [1, 2]}, index=["a", "b"])
        xy = pd.DataFrame({"x": [2, 1], "y": [5, 6]}, index=["b", "a"])
        _, coords, qc = align_spots(expr, xy)
        self.assertEqual(coords.loc["a", "x"], 1)
        self.assertEqual(qc["matched_spots"], 2)


if __name__ == "__main__":
    unittest.main()
