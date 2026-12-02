import unittest
from solution import grade_student


class GradeStudentTests(unittest.TestCase):
    def test_normal_case(self):
        # Обычный случай внутри диапазона B (75-89)
        self.assertEqual(grade_student(82), "B")

    def test_boundary_ninety_is_a(self):
        # Граничный случай: ровно 90 должно давать 'A'
        self.assertEqual(grade_student(90), "A")

    def test_boundary_zero_is_f(self):
        # Граничный случай: 0 должно давать 'F'
        self.assertEqual(grade_student(0), "F")

    def test_invalid_score_raises_value_error(self):
        # Некорректный ввод вне диапазона 0..100 вызывает ValueError
        with self.assertRaises(ValueError):
            grade_student(105)
        with self.assertRaises(ValueError):
            grade_student(-1)

    def test_additional_valid_case_c(self):
        # Дополнительный допустимый сценарий: категория 'C' (50-74)
        self.assertEqual(grade_student(65), "C")

    def test_extra_credit_capped_at_hundred(self):
        # Творческое задание: доп. баллы повышают оценку, но не выше 100
        self.assertEqual(grade_student(86, extra_credit=6), "A")
        self.assertEqual(grade_student(95, extra_credit=20), "A")


if __name__ == "__main__":
    unittest.main()