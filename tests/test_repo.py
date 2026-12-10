import json
import tempfile
import unittest
from pathlib import Path

from scripts.check_repo import ROOT, check_tasks, validate_translations
from src.translate import PIVOT, SOURCE, TARGET, align_rows, compare


class ContractTest(unittest.TestCase):
    def test_clean_clone_fixture_and_task_index(self):
        self.assertEqual(len(check_tasks()), 5)
        self.assertEqual(
            validate_translations(ROOT / "tests/fixtures/translations.jsonl"), 2
        )

    def test_duplicate_id_is_invalid(self):
        fixture = ROOT / "tests/fixtures/translations.jsonl"
        record = fixture.read_text(encoding="utf-8").splitlines()[0]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.jsonl"
            path.write_text(f"{record}\n{record}\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "duplicate ID"):
                validate_translations(path)

    def test_forward_runner_produces_paired_records(self):
        pairs = align_rows(
            [{"id": 1, "text": "source 1"}, {"id": 2, "text": "source 2"}],
            [{"id": 2, "text": "reference 2"}, {"id": 1, "text": "reference 1"}],
        )
        calls = []

        def translate(text, source, target):
            calls.append((text, source, target))
            return f"{target}: {text}"

        rows = list(compare(pairs, translate))
        self.assertEqual(
            calls[:3],
            [
                ("source 1", SOURCE, TARGET),
                ("source 1", SOURCE, PIVOT),
                (rows[0]["pivot_en"], PIVOT, TARGET),
            ],
        )
        self.assertEqual([row["reference"] for row in rows], ["reference 1", "reference 2"])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "forward.jsonl"
            path.write_text(
                "".join(f"{json.dumps(row)}\n" for row in rows), encoding="utf-8"
            )
            self.assertEqual(validate_translations(path), 2)


if __name__ == "__main__":
    unittest.main()
