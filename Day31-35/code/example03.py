"""
函数递归调用 - 函数直接或者间接的调用了自身
1. 收敛条件
2. 递归公式

n! = n * (n-1)!
f(n) = f(n-1) + f(n-2)
1 1 2 3 5 8 13 21 34 55 ...
"""
import sys

sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[2]))

from shared_utils.math_utils import factorial as fac, fib, fib_iterative as fib2, fib_generator as fib3
from shared_utils.timing import timer


def main():
    """主函数"""
    # for val in fib3(20):
    #     print(val)
    # gen = fib3(20)
    # for _ in range(10):
    #     print(next(gen))
    for num in range(1, 121):
        with timer():
            print(f'{num}: {fib(num)}')
    # print(fac(5))
    # print(fac(-5))


if __name__ == '__main__':
    main()
