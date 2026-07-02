import math
import random
import statistics
import time

from concurrent.futures import ProcessPoolExecutor
from multiprocessing import cpu_count

import numpy as np


def factorial_task(n):
    return math.factorial(n)


def primes_task(start, end):
    primes = []

    for num in range(max(2, start), end + 1):
        is_prime = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            primes.append(num)

    return primes


def matrix_task(size):
    a = np.random.randint(0, 10, (size, size))
    b = np.random.randint(0, 10, (size, size))
    c = np.matmul(a, b)

    return c.tolist()


def statistics_task(array):
    return {
        "mean": statistics.mean(array),
        "median": statistics.median(array),
        "std": statistics.stdev(array)
    }


def calculate(request):
    operation = request.operation
    params = request.params

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=cpu_count()) as executor:

        if operation == "factorial":

            n = params["number"]

            if n > 1000:
                return {"error": "Максимум 1000"}

            future = executor.submit(factorial_task, n)

            result = future.result()

        elif operation == "primes":

            start_num = params["start"]
            end_num = params["end"]

            workers = cpu_count()

            step = (end_num - start_num + 1) // workers

            futures = []

            current = start_num

            for i in range(workers):

                s = current

                e = end_num if i == workers - 1 else current + step - 1

                futures.append(
                    executor.submit(primes_task, s, e)
                )

                current = e + 1

            result = []

            for future in futures:
                result.extend(future.result())

            result.sort()

        elif operation == "matrix":

            size = params["size"]

            if size > 200:
                return {"error": "Максимальний розмір 200x200"}

            future = executor.submit(matrix_task, size)

            result = future.result()

        elif operation == "statistics":

            array = params["array"]

            future = executor.submit(statistics_task, array)

            result = future.result()

        else:
            return {"error": "Невідома операція"}

    end = time.perf_counter()

    return {
        "operation": operation,
        "result": result,
        "execution_time": f"{end-start:.4f} sec"
    }