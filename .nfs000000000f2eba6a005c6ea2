# -*- coding: utf-8 -*-
"""taichu 单元测试：合成、分解、指纹、谱链与篡改现形。"""

import math
import unittest

from taichu import TamperError, Taichu


def make_signal(n=64, modes=((3, 1.0, 0.0), (7, 0.5, math.pi / 6))):
    t = Taichu()
    for f, a, p in modes:
        t.add_mode(f, a, p)
    return t, t.synthesize(n)


class TestTaichu(unittest.TestCase):
    def test_synthesize_length_and_range(self):
        _, sig = make_signal(64)
        self.assertEqual(len(sig), 64)
        self.assertTrue(all(math.isfinite(x) for x in sig))

    def test_analyze_recovers_single_mode(self):
        t = Taichu().add_mode(5, 2.0, math.pi / 4)
        sig = t.synthesize(64)
        spec = t.analyze(sig)
        amp, phase = spec[5]
        self.assertAlmostEqual(amp, 2.0, places=6)
        self.assertAlmostEqual(phase, math.pi / 4, places=6)

    def test_multi_mode_spectrum(self):
        t, sig = make_signal(64)
        spec = t.analyze(sig)
        amp3, _ = spec[3]
        amp7, _ = spec[7]
        self.assertAlmostEqual(amp3, 1.0, places=6)
        self.assertAlmostEqual(amp7, 0.5, places=6)

    def test_residual_small(self):
        t, sig = make_signal(64)
        spec = t.analyze(sig)
        self.assertLess(t.residual(sig, spec), 1e-6)

    def test_roundtrip_reconstruct(self):
        t, sig = make_signal(32)
        spec = t.analyze(sig)
        rebuilt = t.reconstruct(spec, 32)
        self.assertLess(max(abs(a - b) for a, b in zip(sig, rebuilt)), 1e-6)

    def test_fingerprint_deterministic(self):
        _, sig = make_signal(64)
        s1 = Taichu().seal(sig)[0]
        s2 = Taichu().seal(sig)[0]
        self.assertEqual(Taichu().fingerprint(s1), Taichu().fingerprint(s2))

    def test_fingerprint_changes_on_tamper(self):
        _, sig = make_signal(64)
        t = Taichu()
        spec, fp = t.seal(sig)
        tampered = list(sig)
        tampered[10] += 0.01
        spec2 = t.analyze(tampered)
        self.assertFalse(t.verify(spec2, fp))

    def test_verify_ok(self):
        _, sig = make_signal(64)
        t = Taichu()
        spec, fp = t.seal(sig)
        self.assertTrue(t.verify(spec, fp))

    def test_verify_signal_raises_on_tamper(self):
        _, sig = make_signal(64)
        t = Taichu()
        _, fp = t.seal(sig)
        tampered = list(sig)
        tampered[3] += 0.5
        with self.assertRaises(TamperError):
            t.verify_signal(tampered, fp)

    def test_chain_verify_ok(self):
        _, s1 = make_signal(64)
        _, s2 = make_signal(48)
        _, s3 = make_signal(32)
        t = Taichu()
        chain = t.seal_chain([s1, s2, s3])
        self.assertTrue(t.verify_chain([s1, s2, s3], chain))

    def test_chain_detects_break(self):
        _, s1 = make_signal(64)
        _, s2 = make_signal(48)
        _, s3 = make_signal(32)
        t = Taichu()
        chain = t.seal_chain([s1, s2, s3])
        # 篡改中间信号 → 篡改现形
        bad = list(s2)
        bad[5] += 0.3
        with self.assertRaises(TamperError):
            t.verify_chain([s1, bad, s3], chain)
        # 抽掉一环 → 断链现形
        with self.assertRaises(TamperError):
            t.verify_chain([s1, s2, s3], chain[:2])

    def test_invalid_inputs(self):
        t = Taichu()
        with self.assertRaises(ValueError):
            t.synthesize(0)
        with self.assertRaises(ValueError):
            t.add_mode(-1, 1.0)
        with self.assertRaises(ValueError):
            t.add_mode(1, -0.5)
        with self.assertRaises(ValueError):
            t.analyze([1.0])


if __name__ == "__main__":
    unittest.main()
