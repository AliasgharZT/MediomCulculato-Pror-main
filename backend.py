
import math
import numpy as np
import re

class CalculatorBackend:
    def __init__(self):
        self.current_value = 0
        self.last_operation = None
        self.memory = 0
        self.history = []
    
    def calculate_expression(self, expression):
        """Evaluate basic arithmetic expressions safely"""
        try:
            # Clean the expression
            expression = expression.replace(' ', '').replace('×', '*').replace('÷', '/')
            
            # Security: Only allow safe characters
            safe_pattern = r'^[0-9+\-*/().^eπsincostanlogsqrtabspowfactorial]+$'
            if not re.match(safe_pattern, expression):
                raise ValueError("Invalid characters in expression")
            
            # Safe evaluation context
            safe_dict = {
                'sin': math.sin, 'cos': math.cos, 'tan': math.tan,
                'sinh': math.sinh, 'cosh': math.cosh, 'tanh': math.tanh,
                'cot': lambda x: 1/math.tan(x), 'coth': lambda x: 1/math.tanh(x),
                'log': math.log10, 'ln': math.log, 'sqrt': math.sqrt,
                'abs': abs, 'pow': pow, 'factorial': math.factorial,
                'pi': math.pi, 'e': math.e,
            }
            
            result = eval(expression, {"__builtins__": {}}, safe_dict)
            
            # Add to history
            self.history.append(f"{expression} = {result}")
            if len(self.history) > 10:  # Keep last 10 calculations
                self.history.pop(0)
                
            return result
        except ZeroDivisionError:
            raise ValueError("Division by zero")
        except ValueError as e:
            raise ValueError(f"Math error: {str(e)}")
        except Exception as e:
            raise ValueError(f"Invalid expression: {str(e)}")
    
    def scientific_function(self, func, value):
        """Handle scientific functions with better error handling"""
        try:
            if func == 'sin':
                return math.sin(math.radians(value))
            elif func == 'cos':
                return math.cos(math.radians(value))
            elif func == 'tan':
                return math.tan(math.radians(value))
            elif func == 'cot':
                result = math.tan(math.radians(value))
                if result == 0:
                    raise ValueError("Cotangent undefined")
                return 1 / result
            elif func == 'sinh':
                return math.sinh(value)
            elif func == 'cosh':
                return math.cosh(value)
            elif func == 'tanh':
                return math.tanh(value)
            elif func == 'coth':
                result = math.tanh(value)
                if result == 0:
                    raise ValueError("Hyperbolic cotangent undefined")
                return 1 / result
            elif func == '√':
                if value < 0:
                    raise ValueError("Square root of negative number")
                return math.sqrt(value)
            elif func == 'x²':
                return value ** 2
            elif func == 'x³':
                return value ** 3
            elif func == 'log':
                if value <= 0:
                    raise ValueError("Logarithm undefined for non-positive numbers")
                return math.log10(value)
            elif func == 'ln':
                if value <= 0:
                    raise ValueError("Natural log undefined for non-positive numbers")
                return math.log(value)
            elif func == 'e^x':
                return math.exp(value)
            elif func == '10^x':
                return 10 ** value
            elif func == 'π':
                return math.pi
            elif func == 'e':
                return math.e
            elif func == 'n!':
                if value < 0 or value != int(value):
                    raise ValueError("Factorial requires non-negative integer")
                return math.factorial(int(value))
            elif func == '1/x':
                if value == 0:
                    raise ValueError("Division by zero")
                return 1 / value
            else:
                return value
        except Exception as e:
            raise ValueError(str(e))
    
    def solve_2x2_linear(self, input_text):
        """Solve 2x2 system of linear equations with validation"""
        try:
            coefficients = [float(x.strip()) for x in input_text.split(',')]
            if len(coefficients) != 6:
                raise ValueError("Need exactly 6 coefficients")
            
            a = np.array([[coefficients[0], coefficients[1]], 
                         [coefficients[3], coefficients[4]]])
            b = np.array([coefficients[2], coefficients[5]])
            
            # Check determinant
            det = np.linalg.det(a)
            if abs(det) < 1e-10:
                raise ValueError("System has no unique solution (determinant ≈ 0)")
            
            solution = np.linalg.solve(a, b)
            x, y = solution[0], solution[1]
            
            return f"x = {x:.6f}, y = {y:.6f}"
        except np.linalg.LinAlgError:
            raise ValueError("No unique solution exists")
        except Exception as e:
            raise ValueError(f"Invalid input: {str(e)}")
    
    def solve_3x3_linear(self, input_text):
        """Solve 3x3 system of linear equations with validation"""
        try:
            coefficients = [float(x.strip()) for x in input_text.split(',')]
            if len(coefficients) != 12:
                raise ValueError("Need exactly 12 coefficients")
            
            a = np.array([
                [coefficients[0], coefficients[1], coefficients[2]],
                [coefficients[4], coefficients[5], coefficients[6]],
                [coefficients[8], coefficients[9], coefficients[10]]
            ])
            b = np.array([coefficients[3], coefficients[7], coefficients[11]])
            
            # Check determinant
            det = np.linalg.det(a)
            if abs(det) < 1e-10:
                raise ValueError("System has no unique solution (determinant ≈ 0)")
            
            solution = np.linalg.solve(a, b)
            x, y, z = solution[0], solution[1], solution[2]
            
            return f"x = {x:.6f}, y = {y:.6f}, z = {z:.6f}"
        except np.linalg.LinAlgError:
            raise ValueError("No unique solution exists")
        except Exception as e:
            raise ValueError(f"Invalid input: {str(e)}")
    
    def calculate_factorial(self, input_text):
        """Calculate factorial with validation"""
        try:
            n = float(input_text.strip())
            if n < 0 or n != int(n):
                raise ValueError("Factorial requires non-negative integer")
            if n > 1000:
                raise ValueError("Number too large for factorial")
            return math.factorial(int(n))
        except ValueError as e:
            raise ValueError(f"Invalid input: {str(e)}")
    
    def calculate_power(self, input_text):
        """Calculate power with validation"""
        try:
            values = [x.strip() for x in input_text.split(',')]
            if len(values) != 2:
                raise ValueError("Need base and exponent separated by comma")
            
            base = float(values[0])
            exponent = float(values[1])
            
            # Check for mathematical validity
            if base == 0 and exponent < 0:
                raise ValueError("Zero cannot be raised to negative power")
            if base < 0 and exponent != int(exponent):
                raise ValueError("Negative base with fractional exponent")
            
            result = math.pow(base, exponent)
            if abs(result) > 1e308:
                raise ValueError("Result too large")
                
            return result
        except Exception as e:
            raise ValueError(f"Power calculation error: {str(e)}")
    
    def calculate_logarithm(self, input_text):
        """Calculate logarithm with comprehensive validation"""
        try:
            values = [x.strip() for x in input_text.split(',')]
            if len(values) != 2:
                raise ValueError("Need value and base separated by comma")
            
            value = float(values[0])
            base = float(values[1])
            
            if value <= 0:
                raise ValueError("Logarithm value must be positive")
            if base <= 0 or base == 1:
                raise ValueError("Logarithm base must be positive and not equal to 1")
            
            return math.log(value, base)
        except Exception as e:
            raise ValueError(f"Logarithm error: {str(e)}")
    
    def parse_linear_equation(self, equation):
        """Enhanced linear equation parser"""
        try:
            # Normalize the equation
            equation = equation.replace(' ', '').lower()
            
            if '=' not in equation:
                raise ValueError("Equation must contain '='")
            
            left_side, right_side = equation.split('=')
            
            # Handle multiple x terms
            x_pattern = r'([+-]?\d*\.?\d*)x'
            x_terms = re.findall(x_pattern, left_side)
            
            total_coeff = 0
            for term in x_terms:
                if term == '' or term == '+':
                    total_coeff += 1
                elif term == '-':
                    total_coeff -= 1
                else:
                    total_coeff += float(term)
            
            # Remove x terms to find constants on left side
            left_without_x = re.sub(x_pattern, '', left_side)
            left_constant = 0
            if left_without_x:
                left_constant = eval(left_without_x.replace('+', ' +').replace('-', ' -').strip())
            
            right_constant = eval(right_side.replace('+', ' +').replace('-', ' -').strip())
            
            constant = right_constant - left_constant
            
            return total_coeff, constant
        except Exception as e:
            raise ValueError(f"Equation parsing error: {str(e)}")
    
    def solve_linear_equation(self, equation):
        """Solve linear equation with better error messages"""
        try:
            coeff, constant = self.parse_linear_equation(equation)
            
            if coeff == 0:
                if constant == 0:
                    return "Infinite solutions (0 = 0)"
                else:
                    return "No solution (contradiction)"
            
            solution = constant / coeff
            return f"x = {solution:.6f}"
        except Exception as e:
            raise ValueError(f"Solution error: {str(e)}")
    
    def memory_store(self, value):
        """Store value in memory"""
        self.memory = value
    
    def memory_recall(self):
        """Recall value from memory"""
        return self.memory
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
    
    def memory_add(self, value):
        """Add value to memory"""
        self.memory += value
    
    def memory_subtract(self, value):
        """Subtract value from memory"""
        self.memory -= value
    
    def get_history(self):
        """Get calculation history"""
        return self.history.copy()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
