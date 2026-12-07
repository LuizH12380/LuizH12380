import datetime as dt
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))

from stats import streaks  # noqa: E402


def cal(start: str, counts: list[int]) -> dict[str, int]:
    first = dt.date.fromisoformat(start)
    return {(first + dt.timedelta(days=i)).isoformat(): c for i, c in enumerate(counts)}


class StreakTest(unittest.TestCase):
    # 2026-12-03 é quinta-feira; 05 e 06 são sábado e domingo; 07 é segunda.

    def test_fim_de_semana_nao_quebra_nem_conta(self):
        days = cal("2026-12-03", [5, 93, 0, 0, 249])
        s = streaks(days, dt.date(2026, 12, 7))
        self.assertEqual(s["current"], 3)
        self.assertEqual(s["current_start"], dt.date(2026, 12, 3))

    def test_contribuicao_no_fim_de_semana_nao_conta(self):
        days = cal("2026-12-04", [1, 7, 7, 1])
        s = streaks(days, dt.date(2026, 12, 7))
        self.assertEqual(s["current"], 2)

    def test_dia_util_sem_contribuicao_quebra(self):
        days = cal("2026-12-01", [1, 0, 1, 1])
        s = streaks(days, dt.date(2026, 12, 4))
        self.assertEqual(s["current"], 2)
        self.assertEqual(s["longest"], 2)

    def test_hoje_sem_contribuicao_ainda_nao_quebra(self):
        days = cal("2026-12-03", [1, 1, 0, 0, 0])
        s = streaks(days, dt.date(2026, 12, 7))
        self.assertEqual(s["current"], 2)

    def test_sem_contribuicoes(self):
        s = streaks(cal("2026-12-01", [0, 0]), dt.date(2026, 12, 3))
        self.assertEqual((s["current"], s["longest"]), (0, 0))


if __name__ == "__main__":
    unittest.main()
