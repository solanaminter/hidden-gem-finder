import tempfile
import unittest
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import run_experiments as experiments
from gemsim import detectors
from gemsim.scouts import Scout


class ExperimentTests(unittest.TestCase):
    def test_g2_shares_worlds_without_changing_row_order(self):
        with patch.object(experiments, "simulate", wraps=experiments.simulate) as simulate, \
             patch.object(experiments, "write_csv") as write_csv:
            experiments.run_g2([0, 1], herd_fracs=(0.4,), tag="test")

        self.assertEqual(simulate.call_count, 2)
        _, rows = write_csv.call_args.args
        self.assertEqual([(row["detector"], row["seed"]) for row in rows],
                         [("naive", 0), ("naive", 1), ("gem", 0), ("gem", 1)])
        self.assertEqual([row["cascade_size"] for row in rows[:2]],
                         [row["cascade_size"] for row in rows[2:]])

    def test_g7_computes_features_once_per_window(self):
        with tempfile.TemporaryDirectory() as directory, \
             patch.object(experiments, "FIG", directory), \
             patch.object(experiments, "write_csv") as write_csv, \
             patch.object(detectors, "compute_features",
                          wraps=detectors.compute_features) as compute_features:
            experiments.run_g7([0], n_rounds=2, shift_at=1, window=1)

        self.assertEqual(compute_features.call_count, 2)
        _, rows = write_csv.call_args.args
        self.assertEqual([row["window_end"] for row in rows], [1, 2])
        self.assertEqual(rows[0]["precision_adaptive"], rows[0]["precision_fixed"])

    def test_scout_scores_follow_current_ratings_and_preserve_ties(self):
        rng = np.random.default_rng(0)
        world = SimpleNamespace(n=4, attention=np.zeros(4),
                                stars=[[4., 4.], [2., 5.], [5., 5.], [1., 1.]])
        expert = Scout(rng, 0, strategy="expert", diligence=2)
        contrarian = Scout(rng, 1, strategy="contrarian", diligence=2)

        self.assertEqual(expert.sample(world, rng), [2, 0])
        self.assertEqual(contrarian.sample(world, rng), [1, 3])

        world.stars[2][:] = [1., 1.]
        world.stars[3][1] = 5.
        self.assertEqual(expert.sample(world, rng), [0, 3])
        self.assertEqual(contrarian.sample(world, rng), [3, 1])


if __name__ == "__main__":
    unittest.main()
