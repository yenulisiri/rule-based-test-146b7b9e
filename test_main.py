import unittest
from unittest.mock import patch, MagicMock
from calculator import Calculator
from calculator_ui import CalculatorUI


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        result = self.calculator.add(5, 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        result = self.calculator.add(5, -3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        result = self.calculator.add(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        result = self.calculator.subtract(5, 3)
        self.assertEqual(result, 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        result = self.calculator.subtract(-5, -3)
        self.assertEqual(result, -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        result = self.calculator.subtract(5, -3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        result = self.calculator.subtract(5, 0)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        result = self.calculator.multiply(5, 3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        result = self.calculator.multiply(-5, -3)
        self.assertEqual(result, 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        result = self.calculator.multiply(5, -3)
        self.assertEqual(result, -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        result = self.calculator.multiply(5, 0)
        self.assertEqual(result, 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        result = self.calculator.divide(15, 3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_negative_numbers(self):
        result = self.calculator.divide(-15, -3)
        self.assertEqual(result, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_divide_mixed_numbers(self):
        result = self.calculator.divide(15, -3)
        self.assertEqual(result, -5)
        self.assertEqual(self.calculator.getResult(), -5)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)

    def test_get_result(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

    def test_initial_result_is_zero(self):
        self.assertEqual(self.calculator.result, 0.0)

    def test_add_and_get_result(self):
        self.calculator.add(10, 5)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_subtract_and_get_result(self):
        self.calculator.subtract(10, 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_and_get_result(self):
        self.calculator.multiply(10, 5)
        self.assertEqual(self.calculator.getResult(), 50)

    def test_divide_and_get_result(self):
        self.calculator.divide(10, 5)
        self.assertEqual(self.calculator.getResult(), 2)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_addition(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Thank you for using" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_subtraction(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Thank you for using" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('builtins.print')
    def test_start_multiplication(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Thank you for using" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['4', '6', '2', '6'])
    @patch('builtins.print')
    def test_start_division(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Thank you for using" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('builtins.print')
    def test_start_clear(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Calculator cleared!" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['6'])
    @patch('builtins.print')
    def test_start_exit(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Thank you for using" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('builtins.print')
    def test_start_invalid_choice(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Invalid choice" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['4', '5', '0', '6'])
    @patch('builtins.print')
    def test_start_division_by_zero(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Cannot divide by zero" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['1', 'a', '5', '6'])
    @patch('builtins.print')
    def test_start_invalid_number_input(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Please enter a valid number" in str(call)]
        self.assertTrue(len(calls) > 0)

    @patch('builtins.input', side_effect=['1', '5', 'b', '6'])
    @patch('builtins.print')
    def test_start_invalid_second_number_input(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Please enter a valid number" in str(call)]
        self.assertTrue(len(calls) > 0)

    def test_getNumberInput_valid_input(self):
        with patch('builtins.input', return_value='10'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 10.0)

    def test_getNumberInput_invalid_then_valid_input(self):
        with patch('builtins.input', side_effect=['invalid', '10']):
            with patch('builtins.print') as mock_print:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 10.0)
                mock_print.assert_called_with("Please enter a valid number!")

    @patch('builtins.print')
    def test_showMenu(self, mock_print):
        self.ui.showMenu()
        mock_print.assert_any_call("--- Calculator Menu ---")

    @patch('builtins.input', side_effect=KeyboardInterrupt())
    @patch('builtins.print')
    def test_keyboard_interrupt(self, mock_print, mock_input):
        self.ui.start()
        mock_print.assert_called_with("\nGoodbye!")

    @patch('builtins.input', side_effect=[Exception("Test Exception")])
    @patch('builtins.print')
    def test_exception_handling(self, mock_print, mock_input):
        self.ui.start()
        calls = [call for call in mock_print.call_args_list if "Error: Test Exception" in str(call)]
        self.assertTrue(len(calls) > 0)


if __name__ == '__main__':
    unittest.main()