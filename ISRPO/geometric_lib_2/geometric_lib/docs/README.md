# Math formulas
## Area
- Circle: S = πR²
- Rectangle: S = ab
- Square: S = a²

## Perimeter
- Circle: P = 2πR
- Rectangle: P = 2a + 2b
- Square: P = 4a


# Laboratory tasks
## Solution description
1. Copied recursions from the example
2. Declarated every recursion
3. Did a few commits in process

## Functions descriptions
1. circle.py
    * area: Принимает на вход радиус круга r (int).
    Возвращает площадь круга (int).
    ```python
    def area(r):
        return math.pi * r * r
    ```

    * perimeter: Принимает на вход радиус круга r (int).
    ```python
    def perimeter(r):
        return 2 * math.pi * r
    ```
    Возвращает длину окружности (int).
2. square.py
    * area: Принимает на вход сторону квадрата a (int).
        Возвращает площадь квадрата (int).
    * perimeter: Принимает на вход сторону квадрата a (int).
        Возвращает периметр квадрата (int).
    * square: Принимает число n (int). Возвращает квадрат числа n (int).
3. new_recursions
    * square: Принимает число n, возвращает квадрат числа n
    * add_binary: Возвращает сумму двух десятичных чисел в двоичном формате.
        Параметры:

            a (int): первое десятичное целое число
            b (int): второе десятичное целое число
        Возвращаемое значение:
            binary_sum (str): двоичная строка суммы a и b
## History of changes
* dc35985 (HEAD -> main) saved changes in new_recursions file
* 1ade5fc Added file from the task
* ad6cf3c Added declaration in old files
* d078c8d (origin/main, origin/HEAD) L-03: Docs added
* 8ba9aeb L-03: Circle and square added

