import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from convergence_study import study

class ConvergenceTests(unittest.TestCase):
    def test_order_and_reference(self):
        result = study(timesteps=(0.01, 0.1, 0.02))
        self.assertEqual([x["timestep_s"] for x in result["results"]], [0.1, 0.02, 0.01])
        self.assertEqual(result["results"][-1]["difference_from_finest_m"], 0)
    def test_timestep_has_effect(self):
        rows = study(timesteps=(0.1, 0.01))["results"]
        self.assertNotEqual(rows[0]["peak_altitude_m"], rows[1]["peak_altitude_m"])
    def test_invalid_steps_rejected(self):
        for steps in [(0,), (0.01, 0.01), (0.01, float("nan")), (0.01, -1)]:
            with self.subTest(steps=steps), self.assertRaises(ValueError):
                study(timesteps=steps)
