import unittest
import math

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):

    def test_area_01(self):
        self.assertAlmostEqual(circle.area(1), math.pi)

    def test_area_02(self):
        self.assertAlmostEqual(circle.area(2), 4 * math.pi)

    def test_area_03(self):
        self.assertAlmostEqual(circle.area(3), 9 * math.pi)

    def test_area_04(self):
        self.assertAlmostEqual(circle.area(4), 16 * math.pi)

    def test_area_05(self):
        self.assertAlmostEqual(circle.area(5), 25 * math.pi)

    def test_area_06(self):
        self.assertAlmostEqual(circle.area(6), 36 * math.pi)

    def test_area_07(self):
        self.assertAlmostEqual(circle.area(7), 49 * math.pi)

    def test_area_08(self):
        self.assertAlmostEqual(circle.area(8), 64 * math.pi)

    def test_area_09(self):
        self.assertAlmostEqual(circle.area(9), 81 * math.pi)

    def test_area_10(self):
        self.assertAlmostEqual(circle.area(10), 100 * math.pi)

    def test_area_11(self):
        self.assertAlmostEqual(circle.area(0), 0)

    def test_area_12(self):
        self.assertAlmostEqual(circle.area(0.5), 0.25 * math.pi)

    def test_area_13(self):
        self.assertAlmostEqual(circle.area(1.5), 2.25 * math.pi)

    def test_perimeter_01(self):
        self.assertAlmostEqual(circle.perimeter(1), 2 * math.pi)

    def test_perimeter_02(self):
        self.assertAlmostEqual(circle.perimeter(2), 4 * math.pi)

    def test_perimeter_03(self):
        self.assertAlmostEqual(circle.perimeter(3), 6 * math.pi)

    def test_perimeter_04(self):
        self.assertAlmostEqual(circle.perimeter(4), 8 * math.pi)

    def test_perimeter_05(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)

    def test_perimeter_06(self):
        self.assertAlmostEqual(circle.perimeter(6), 12 * math.pi)

    def test_perimeter_07(self):
        self.assertAlmostEqual(circle.perimeter(7), 14 * math.pi)

    def test_perimeter_08(self):
        self.assertAlmostEqual(circle.perimeter(8), 16 * math.pi)

    def test_perimeter_09(self):
        self.assertAlmostEqual(circle.perimeter(9), 18 * math.pi)

    def test_perimeter_10(self):
        self.assertAlmostEqual(circle.perimeter(10), 20 * math.pi)

    def test_perimeter_11(self):
        self.assertAlmostEqual(circle.perimeter(0), 0)

    def test_perimeter_12(self):
        self.assertAlmostEqual(circle.perimeter(0.5), math.pi)

    def test_area_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_perimeter_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-1)

    def test_area_string_input(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            circle.perimeter("abc")


class RectangleTestCase(unittest.TestCase):

    def test_area_01(self):
        self.assertEqual(rectangle.area(1, 2), 2)

    def test_area_02(self):
        self.assertEqual(rectangle.area(2, 3), 6)

    def test_area_03(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_area_04(self):
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_area_05(self):
        self.assertEqual(rectangle.area(5, 6), 30)

    def test_area_06(self):
        self.assertEqual(rectangle.area(6, 7), 42)

    def test_area_07(self):
        self.assertEqual(rectangle.area(7, 8), 56)

    def test_area_08(self):
        self.assertEqual(rectangle.area(8, 9), 72)

    def test_area_09(self):
        self.assertEqual(rectangle.area(9, 10), 90)

    def test_area_10(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_11(self):
        self.assertEqual(rectangle.area(0, 5), 0)

    def test_area_12(self):
        self.assertEqual(rectangle.area(5, 0), 0)

    def test_area_13(self):
        self.assertEqual(rectangle.area(0, 0), 0)

    def test_perimeter_01(self):
        self.assertEqual(rectangle.perimeter(1, 2), 6)

    def test_perimeter_02(self):
        self.assertEqual(rectangle.perimeter(2, 3), 10)

    def test_perimeter_03(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_perimeter_04(self):
        self.assertEqual(rectangle.perimeter(4, 5), 18)

    def test_perimeter_05(self):
        self.assertEqual(rectangle.perimeter(5, 6), 22)

    def test_perimeter_06(self):
        self.assertEqual(rectangle.perimeter(6, 7), 26)

    def test_perimeter_07(self):
        self.assertEqual(rectangle.perimeter(7, 8), 30)

    def test_perimeter_08(self):
        self.assertEqual(rectangle.perimeter(8, 9), 34)

    def test_perimeter_09(self):
        self.assertEqual(rectangle.perimeter(9, 10), 38)

    def test_perimeter_10(self):
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_perimeter_11(self):
        self.assertEqual(rectangle.perimeter(0, 5), 10)

    def test_perimeter_12(self):
        self.assertEqual(rectangle.perimeter(5, 0), 10)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.area(-2, 5)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(3, -4)

    def test_area_string_input(self):
        with self.assertRaises(TypeError):
            rectangle.area("abc", 5)

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(3, "abc")


class SquareTestCase(unittest.TestCase):

    def test_area_01(self):
        self.assertEqual(square.area(1), 1)

    def test_area_02(self):
        self.assertEqual(square.area(2), 4)

    def test_area_03(self):
        self.assertEqual(square.area(3), 9)

    def test_area_04(self):
        self.assertEqual(square.area(4), 16)

    def test_area_05(self):
        self.assertEqual(square.area(5), 25)

    def test_area_06(self):
        self.assertEqual(square.area(6), 36)

    def test_area_07(self):
        self.assertEqual(square.area(7), 49)

    def test_area_08(self):
        self.assertEqual(square.area(8), 64)

    def test_area_09(self):
        self.assertEqual(square.area(9), 81)

    def test_area_10(self):
        self.assertEqual(square.area(10), 100)

    def test_area_11(self):
        self.assertEqual(square.area(0), 0)

    def test_area_12(self):
        self.assertEqual(square.area(0.5), 0.25)

    def test_area_13(self):
        self.assertEqual(square.area(1.5), 2.25)

    def test_perimeter_01(self):
        self.assertEqual(square.perimeter(1), 4)

    def test_perimeter_02(self):
        self.assertEqual(square.perimeter(2), 8)

    def test_perimeter_03(self):
        self.assertEqual(square.perimeter(3), 12)

    def test_perimeter_04(self):
        self.assertEqual(square.perimeter(4), 16)

    def test_perimeter_05(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_06(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_perimeter_07(self):
        self.assertEqual(square.perimeter(7), 28)

    def test_perimeter_08(self):
        self.assertEqual(square.perimeter(8), 32)

    def test_perimeter_09(self):
        self.assertEqual(square.perimeter(9), 36)

    def test_perimeter_10(self):
        self.assertEqual(square.perimeter(10), 40)

    def test_perimeter_11(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_12(self):
        self.assertEqual(square.perimeter(0.5), 2)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            square.area(-3)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            square.perimeter(-3)

    def test_area_string_input(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            square.perimeter("abc")


class TriangleTestCase(unittest.TestCase):

    def test_area_01(self):
        self.assertEqual(triangle.area(3, 4), 6)

    def test_area_02(self):
        self.assertEqual(triangle.area(4, 5), 10)

    def test_area_03(self):
        self.assertEqual(triangle.area(5, 6), 15)

    def test_area_04(self):
        self.assertEqual(triangle.area(6, 7), 21)

    def test_area_05(self):
        self.assertEqual(triangle.area(7, 8), 28)

    def test_area_06(self):
        self.assertEqual(triangle.area(8, 9), 36)

    def test_area_07(self):
        self.assertEqual(triangle.area(10, 6), 30)

    def test_area_08(self):
        self.assertEqual(triangle.area(12, 5), 30)

    def test_area_09(self):
        self.assertEqual(triangle.area(2, 2), 2)

    def test_area_10(self):
        self.assertEqual(triangle.area(0, 4), 0)

    def test_area_11(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_12(self):
        self.assertEqual(triangle.area(0, 0), 0)

    def test_area_13(self):
        self.assertEqual(triangle.area(1.5, 2), 1.5)

    def test_perimeter_01(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_02(self):
        self.assertEqual(triangle.perimeter(4, 5, 6), 15)

    def test_perimeter_03(self):
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)

    def test_perimeter_04(self):
        self.assertEqual(triangle.perimeter(6, 8, 10), 24)

    def test_perimeter_05(self):
        self.assertEqual(triangle.perimeter(2, 3, 4), 9)

    def test_perimeter_06(self):
        self.assertEqual(triangle.perimeter(3, 3, 4), 10)

    def test_perimeter_07(self):
        self.assertEqual(triangle.perimeter(7, 8, 9), 24)

    def test_perimeter_08(self):
        self.assertEqual(triangle.perimeter(10, 10, 10), 30)

    def test_perimeter_09(self):
        self.assertEqual(triangle.perimeter(1, 2, 3), 6)

    def test_perimeter_10(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_perimeter_11(self):
        self.assertEqual(triangle.perimeter(0.5, 1, 1.5), 3)

    def test_perimeter_12(self):
        self.assertEqual(triangle.perimeter(2, 2, 2), 6)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.area(-3, 4)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_area_string_input(self):
        with self.assertRaises(TypeError):
            triangle.area("abc", 4)

    def test_perimeter_string_input(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, "abc", 5)


if __name__ == '__main__':
    unittest.main()
