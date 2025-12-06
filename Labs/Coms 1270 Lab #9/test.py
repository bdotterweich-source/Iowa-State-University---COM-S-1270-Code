from myMathTests import *
#assert divide(x,1) == x
import pytest

def test_add():
    assert add(1,2) == 3
    assert add(-1,1) == 0 
    assert add(-1,-1) == -2

def test_subtract():
    assert subtract(1,1) == 0
    assert subtract(1,-1) == 2
    assert subtract(-1,-1) == 0

def test_multiply():
    assert multiply(1,1) == 1
    assert multiply(1,-1) == -1
    assert multiply(-1,1) == -1
    assert multiply(-1,-1) == 1

def test_divide():
    assert divide(6,3) == 2
    assert divide(10,2) == 5
    assert divide(20,5) == 4
    assert divide(50,2) == 25

def test_power():
    assert power(4,2) == 16
    assert power(3,2) == 9
    assert power(5,2) == 25

def test_factorial():
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(5) == 120

def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(4) is False 

def test_sum_of_digits():
    assert sum_of_digits(123) == 6
    assert sum_of_digits(0) == 0

def test_gcd():
    assert gcd(48,18) == 6
    assert gcd(10,0) == 10

def test_fib():
    assert fib(0) == 0
    assert fib(10) == 55

def test_lcm():
    assert lcm(4,6) == 12
    assert lcm(10,0) == 0

def test_square_root():
    assert square_root(25) == 5
    assert square_root(9) == 3

def test_abs_diff():
    assert abs_diff(5,3) == 2
    assert abs_diff(3,5) == 2

def test_log():
    import math
    assert log(100, base = 10) == 2


def test_mod():
    assert mod(10,3) == 1
    assert mod(-10,3) == 2

def test_mean():
    assert mean([2,4,6,8]) == 5

def test_median():
    assert median([1,3,5]) == 3

def test_mode():
    assert mode([1,2,2,3]) == 2

def test_celsius_to_farenheight():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212

def test_farenheight_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100

def test_inverse():
    assert inverse(2) == 0.5

def test_triangular_number():
    assert triangular_number(1) == 1
    assert triangular_number(3) == 6






