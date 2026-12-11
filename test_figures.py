import unittest

import circle
import rectangle
import square
import triangle


PI = 3.1415926535


class CircleTestCase(unittest.TestCase):
    def test_area_01(self):
        self.assertAlmostEqual(circle.area(1), PI)

    def test_area_02(self):
        self.assertAlmostEqual(circle.area(2), 4 * PI)

    def test_area_03(self):
        self.assertAlmostEqual(circle.area(3), 9 * PI)

    def test_area_04(self):
        self.assertAlmostEqual(circle.area(4), 16 * PI)

    def test_area_05(self):
        self.assertAlmostEqual(circle.area(5), 25 * PI)

    def test_perimeter_01(self):
        self.assertAlmostEqual(circle.perimeter(1), 2 * PI)

    def test_perimeter_02(self):
        self.assertAlmostEqual(circle.perimeter(2), 4 * PI)

    def test_perimeter_03(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * PI)

    def test_perimeter_04(self):
        self.assertAlmostEqual(circle.perimeter(4), 8 * PI)

    def test_perimeter_05(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * PI)

    def test_negative_01(self):
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_negative_02(self):
        with self.assertRaises(ValueError):
            circle.area(-2)

    def test_negative_03(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-1)

    def test_negative_04(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-2)

    def test_negative_05(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_string_01(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_string_02(self):
        with self.assertRaises(TypeError):
            circle.area("5")

    def test_string_03(self):
        with self.assertRaises(TypeError):
            circle.perimeter("abc")

    def test_string_04(self):
        with self.assertRaises(TypeError):
            circle.perimeter("5")

    def test_string_05(self):
        with self.assertRaises(TypeError):
            circle.perimeter("hello")


class RectangleTestCase(unittest.TestCase):
    def test_area_01(self):
        self.assertEqual(rectangle.area(2, 3), 6)

    def test_area_02(self):
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_area_03(self):
        self.assertEqual(rectangle.area(6, 7), 42)

    def test_area_04(self):
        self.assertEqual(rectangle.area(8, 2), 16)

    def test_area_05(self):
        self.assertEqual(rectangle.area(9, 3), 27)

    def test_perimeter_01(self):
        self.assertEqual(rectangle.perimeter(2, 3), 10)

    def test_perimeter_02(self):
        self.assertEqual(rectangle.perimeter(4, 5), 18)

    def test_perimeter_03(self):
        self.assertEqual(rectangle.perimeter(6, 7), 26)

    def test_perimeter_04(self):
        self.assertEqual(rectangle.perimeter(8, 2), 20)

    def test_perimeter_05(self):
        self.assertEqual(rectangle.perimeter(9, 3), 24)

    def test_negative_01(self):
        with self.assertRaises(ValueError):
            rectangle.area(-2, 5)

    def test_negative_02(self):
        with self.assertRaises(ValueError):
            rectangle.area(3, -4)

    def test_negative_03(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-2, 5)

    def test_negative_04(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(3, -4)

    def test_negative_05(self):
        with self.assertRaises(ValueError):
            rectangle.area(-2, -3)

    def test_string_01(self):
        with self.assertRaises(TypeError):
            rectangle.area("abc", 5)

    def test_string_02(self):
        with self.assertRaises(TypeError):
            rectangle.area(3, "abc")

    def test_string_03(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter("abc", 5)

    def test_string_04(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(3, "abc")

    def test_string_05(self):
        with self.assertRaises(TypeError):
            rectangle.area("5", 3)


class SquareTestCase(unittest.TestCase):
    def test_area_01(self):
        self.assertEqual(square.area(2), 4)

    def test_area_02(self):
        self.assertEqual(square.area(3), 9)

    def test_area_03(self):
        self.assertEqual(square.area(4), 16)

    def test_area_04(self):
        self.assertEqual(square.area(5), 25)

    def test_area_05(self):
        self.assertEqual(square.area(6), 36)

    def test_perimeter_01(self):
        self.assertEqual(square.perimeter(2), 8)

    def test_perimeter_02(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_perimeter_03(self):
        self.assertEqual(square.perimeter(4), 16)

    def test_perimeter_04(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_05(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_negative_01(self):
        with self.assertRaises(ValueError):
            square.area(-1)

    def test_negative_02(self):
        with self.assertRaises(ValueError):
            square.area(-2)

    def test_negative_03(self):
        with self.assertRaises(ValueError):
            square.perimeter(-1)

    def test_negative_04(self):
        with self.assertRaises(ValueError):
            square.perimeter(-2)

    def test_negative_05(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_string_01(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_string_02(self):
        with self.assertRaises(TypeError):
            square.area("5")

    def test_string_03(self):
        with self.assertRaises(TypeError):
            square.perimeter("abc")

    def test_string_04(self):
        with self.assertRaises(TypeError):
            square.perimeter("5")

    def test_string_05(self):
        with self.assertRaises(TypeError):
            square.perimeter("hello")


class TriangleTestCase(unittest.TestCase):
    def test_area_01(self):
        self.assertEqual(triangle.area(2, 3), 3)

    def test_area_02(self):
        self.assertEqual(triangle.area(4, 5), 10)

    def test_area_03(self):
        self.assertEqual(triangle.area(6, 7), 21)

    def test_area_04(self):
        self.assertEqual(triangle.area(8, 2), 8)

    def test_area_05(self):
        self.assertEqual(triangle.area(10, 4), 20)

    def test_perimeter_01(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_02(self):
        self.assertEqual(triangle.perimeter(5, 5, 6), 16)

    def test_perimeter_03(self):
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)

    def test_perimeter_04(self):
        self.assertEqual(triangle.perimeter(7, 7, 7), 21)

    def test_perimeter_05(self):
        self.assertEqual(triangle.perimeter(4, 5, 6), 15)

    def test_negative_01(self):
        with self.assertRaises(ValueError):
            triangle.area(-3, 4)

    def test_negative_02(self):
        with self.assertRaises(ValueError):
            triangle.area(3, -4)

    def test_negative_03(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_negative_04(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(3, -4, 5)

    def test_negative_05(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(3, 4, -5)

    def test_string_01(self):
        with self.assertRaises(TypeError):
            triangle.area("abc", 4)

    def test_string_02(self):
        with self.assertRaises(TypeError):
            triangle.area(3, "abc")

    def test_string_03(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("abc", 4, 5)

    def test_string_04(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, "abc", 5)

    def test_string_05(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, 4, "abc")


if __name__ == '__main__':
    unittest.main()
