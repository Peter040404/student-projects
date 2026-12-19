import unittest
from compare import evaluate


class HoldoutTest(unittest.TestCase):
    def test_reproducible_baselines(self):
        scores = evaluate()
        self.assertEqual(scores, evaluate())
        for model in ['knn_5', 'gaussian_nb']:
            self.assertGreater(scores['wine'][model]['macro_f1'],
                               scores['wine']['majority']['macro_f1'])
        self.assertLess(scores['diabetes']['linear']['mae'],
                        scores['diabetes']['median']['mae'])
