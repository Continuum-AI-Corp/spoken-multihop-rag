import unittest

from evaluation.core.metrics import compute_asr_metrics, word_error_rate


class WordErrorRateTest(unittest.TestCase):
    def test_edit_distance_and_reference_denominator(self):
        cases = [
            ("", "", 0.0),
            ("A", "", 1.0),
            ("", "a b c", 1.0),
            ("Hello WORLD", "hello world", 0.0),
            ("a b c d e", "a b c", 2 / 3),
            ("a b c", "a b c d e", 2 / 5),
            ("a a", "a b", 1 / 2),
            ("café ou thé", "Café et thé", 1 / 3),
        ]
        for hyp, ref, wer in cases:
            with self.subTest(hyp=hyp, ref=ref):
                self.assertEqual(word_error_rate(hyp, ref), wer)

    def test_aggregate_uses_the_same_metric(self):
        report = compute_asr_metrics(["a b", "a b c d e"], ["a b", "a b c"])
        self.assertEqual(report["wer"], 1 / 3)
        self.assertEqual(report["n"], 2)
