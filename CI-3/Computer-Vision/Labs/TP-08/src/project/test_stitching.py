"""Verification de l'alignement, des permutations et du programme complet."""
import itertools
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import cv2
import numpy as np

from main import StitchingError, blend_images, projected_corners, stitch_images


def make_scene():
    rng = np.random.default_rng(7)
    scene = rng.integers(40, 220, (320, 1000, 3), dtype=np.uint8)
    scene = cv2.GaussianBlur(scene, (3, 3), 0)
    for _ in range(180):
        center = tuple(int(v) for v in rng.integers((10, 10), (990, 310)))
        color = tuple(int(v) for v in rng.integers(0, 256, 3))
        cv2.circle(scene, center, int(rng.integers(3, 12)), color, -1)
    cv2.rectangle(scene, (465, 135), (530, 180), (0, 0, 0), -1)
    return scene


class StitchingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scene = make_scene()
        # Les vues exterieures ne se recouvrent pas : passage par la vue centrale.
        cls.images = [cls.scene[:, x:x + 460].copy() for x in (0, 270, 540)]

    def test_all_six_orders_and_alignment(self):
        expected, report = stitch_images(self.images, max_size=1000)
        self.assertEqual(len(report["pairs"]), 2)
        self.assertEqual(len(report["images"]), 3)
        self.assertTrue(all(report["reference"] in (pair["first"], pair["second"])
                            for pair in report["pairs"]))
        self.assertLessEqual(abs(expected.shape[1] - 1000), 3)
        self.assertLessEqual(abs(expected.shape[0] - 320), 3)
        # Retrouver le panorama dans la scene connue, pas seulement sa taille.
        needle = self.scene[30:290, 30:970]
        match = cv2.matchTemplate(expected, needle, cv2.TM_SQDIFF_NORMED)
        score, _, location, _ = cv2.minMaxLoc(match)
        self.assertLess(score, 0.002)
        x, y = location
        black_region = expected[y + 120:y + 140, x + 450:x + 490]
        self.assertLess(float(black_region.mean()), 1)
        for order in itertools.permutations(range(3)):
            with self.subTest(order=order):
                actual, actual_report = stitch_images([self.images[i] for i in order], 1000)
                self.assertTrue(np.array_equal(actual, expected))
                self.assertEqual(actual_report, report)

    def test_duplicate_does_not_change_result(self):
        expected, _ = stitch_images(self.images, 1000)
        actual, report = stitch_images(self.images + [self.images[0].copy()], 1000)
        self.assertTrue(np.array_equal(expected, actual))
        self.assertEqual(len(report["images"]), 3)

    def test_invalid_inputs(self):
        for images in ([], [self.images[0]], [self.images[0], self.images[0].copy()],
                       [np.zeros((20, 20), np.uint8)], [self.images[0].astype(float)]):
            with self.subTest(count=len(images)), self.assertRaises(StitchingError):
                stitch_images(images)
        with self.assertRaises(StitchingError):
            stitch_images(self.images, max_size=0)

    def test_disconnected_images_are_rejected(self):
        with self.assertRaisesRegex(StitchingError, "deconnecte"):
            stitch_images([self.images[0], np.zeros((320, 460, 3), np.uint8)])

    def test_black_pixels_and_canvas_limit(self):
        black = np.zeros((40, 60, 3), np.uint8)
        blended = blend_images([black, black], [np.eye(3), np.eye(3)])
        self.assertEqual(blended.shape, black.shape)
        self.assertFalse(blended.any())
        with self.assertRaisesRegex(StitchingError, "Canevas"):
            blend_images([black], [np.eye(3)], max_canvas_pixels=100)

    def test_projective_horizon_is_rejected(self):
        homography = np.array([[1, 0, 0], [0, 1, 0], [-0.01, 0, 1]])
        with self.assertRaisesRegex(StitchingError, "horizon"):
            projected_corners(self.images[0], homography)

    def test_cli_reads_writes_and_verifies_order(self):
        output_root = Path(__file__).resolve().parent / "output"
        output_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="test-", dir=output_root) as temporary:
            folder = Path(temporary)
            self.assertTrue(folder.resolve().is_relative_to(output_root))
            paths = [folder / f"vue été-{i}.png" for i in range(3)]
            for image, path in zip(self.images, paths):
                cv2.imencode(".png", image)[1].tofile(path)
            output = folder / "resultat/panorama.png"
            process = subprocess.run(
                [sys.executable, str(Path(__file__).with_name("main.py")),
                 *map(str, reversed(paths)), "-o", str(output), "--verify-order"],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(process.returncode, 0, process.stderr)
            saved = cv2.imdecode(np.fromfile(output, np.uint8), cv2.IMREAD_COLOR)
            expected, _ = stitch_images(self.images)
            self.assertTrue(np.array_equal(saved, expected))
            report = json.loads(output.with_suffix(".png.json").read_text())
            self.assertTrue(report["order_verified"])
            self.assertEqual(report["panorama"]["width"], saved.shape[1])

    def test_existing_photos_in_both_orders(self):
        folder = Path(__file__).resolve().parent.parent / "exercice 8"
        images = [cv2.imread(str(folder / f"img{i}.jpeg")) for i in (1, 2)]
        self.assertTrue(all(image is not None for image in images))
        forward, _ = stitch_images(images, 1000)
        backward, _ = stitch_images(images[::-1], 1000)
        self.assertTrue(np.array_equal(forward, backward))


if __name__ == "__main__":
    unittest.main()
