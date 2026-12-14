import tempfile
import unittest
from pathlib import Path

import app


class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.folder = Path(self.tmp.name)

    def opts(self, *args):
        return app.parser().parse_args([str(self.folder), *args])

    def test_empty(self):
        with self.assertRaises(ValueError):
            app.execute(self.opts())

    def test_preview_change(self):
        self.sample()
        view, signature = app.execute(self.opts())
        self.assertIn("Preview only", view[0])
        self.assertFalse(any(p.is_dir() for p in self.folder.iterdir()))
        p = next(self.folder.iterdir())
        p.write_bytes(p.read_bytes() + b"extra")
        with self.assertRaisesRegex(ValueError, "changed"):
            app.execute(self.opts(), True, signature)


    def sample(self):
        app.Image.new("RGBA", (100, 50), (255, 0, 0, 0)).save(self.folder / "雪.png")

    def test_formats(self):
        self.sample()
        for fmt in ["jpg", "webp", "png"]:
            app.execute(self.opts("--format", fmt, "--edge", "40"), True)
            with app.Image.open(next(self.folder.glob(f"*/001_雪.{fmt}"))) as pic:
                self.assertEqual(pic.size, (40, 20))
                self.assertEqual(pic.getpixel((2, 2))[-1], 255 if fmt == "jpg" else 0)
        self.assertTrue((self.folder / "雪.png").exists())

    def test_bad_input(self):
        self.sample()
        with self.assertRaises(ValueError):
            app.execute(self.opts("--quality", "0"))
        (self.folder / "bad.jpg").write_bytes(b"not a photo")
        with self.assertRaises(OSError):
            app.execute(self.opts())


if __name__ == "__main__":
    unittest.main()
