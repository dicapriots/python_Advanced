import time as t
class Timer:

    def timer(fx):
        def wrapper(*args):
            print(f"Starting {fx.__name__}")
            start = t.perf_counter()
            result = fx(*args)
            end = t.perf_counter()
            print(f"The elapsed time is {end-start}")
            return result
        return wrapper

    @timer
    def print_five(string):

        for i in range(0,5):
            print(string)

        return

   
    print_five("qwertyuiop")


