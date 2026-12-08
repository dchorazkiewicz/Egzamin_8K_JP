import unittest

from scripts.analizy_polski import ANALYSIS, CONTENT, collect_sections, compile_dictionary, load


class AnalizyPolskiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.works = compile_dictionary()

    def sections(self, task):
        path = CONTENT / task
        return collect_sections(path, load(path / "zadanie.yml"), self.works)

    def test_scored_examples_keep_their_own_title_and_subquestion(self):
        sections = self.sections("2026/styczen-probny/zadania/07")
        answers = [s for s in sections if s["type"] == "przyklady" and s["unit"].endswith("/07.2")]
        self.assertEqual([(s["works"], s["points"], s["role"]) for s in answers], [
            (["zemsta"], 2, "przyklad_pelny"),
            (["pan-tadeusz"], 1, "przyklad_czesciowy"),
            (["maly-ksiaze"], 0, "przyklad_zero"),
        ])
        zero = next(s for s in sections if (s["path"] or "").endswith("przyklad-02.md"))
        self.assertEqual(zero["points"], 0)
        self.assertEqual(zero["pages"], [5])

    def test_cover_titles_and_distinct_examples_are_indexed(self):
        sections = self.sections("2026/styczen-probny/zadania/16")
        for role in ("polecenie", "wymagania"):
            titles = {work for s in sections if s["role"] == role for work in s["works"]}
            self.assertEqual(titles, {"artysta", "zemsta"})
        full = [s["works"] for s in sections if s["role"] == "przyklad_pelny"]
        self.assertEqual(full, [["zemsta"], ["artysta"]])

    def test_six_unscored_components_link_to_curated_scenes(self):
        sections = self.sections("2026/maj-glowny/zadania/09")
        self.assertEqual([s["works"] for s in sections if s["role"] == "wymagania"], [["maly-ksiaze"]])
        parts = [s for s in sections if s["role"] == "przyklad_skladnik"]
        self.assertEqual(len(parts), 6)
        self.assertIn("ukąszeniu przez żmiję", parts[3]["text"])
        self.assertTrue(all(s["points"] is None and s["url"] for s in parts))
        scenes = load(ANALYSIS / "macierze/sceny-literackie.yml")["rekordy"]
        positions = [p["zrodlo"]["pozycja"] for s in scenes for p in s["dowody_cke"]
                     if p["sesja"] == "2026" and p["zadanie"] == "9"]
        self.assertEqual(sorted(positions), list(range(1, 7)))

    def test_essay_total_uses_all_eight_criteria(self):
        sections = self.sections("2022/maj-glowny/zadania/19")
        essay = next(s for s in sections if s["unit"].endswith("/temat-1") and s["type"] == "przyklady")
        self.assertEqual(essay["criterion_points"], [2, 5, 2, 2, 2, 4, 2, 1])
        self.assertEqual(essay["points"], 20)
        self.assertEqual(essay["role"], "przyklad_pelny")


if __name__ == "__main__":
    unittest.main()
