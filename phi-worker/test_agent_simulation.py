import unittest

import agent_simulation


class AgentSimulationTests(unittest.TestCase):
    def test_full_local_simulation_passes(self):
        report = agent_simulation.execute()
        self.assertEqual(report["release_gate"], "PASS")
        self.assertGreaterEqual(report["summary"]["total"], 10)
        self.assertNotIn("Synthetic normal workflow assessment", str(report))


if __name__ == "__main__":
    unittest.main()
