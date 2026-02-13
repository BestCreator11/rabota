import webbrowser
import time

def validator(func):
    def wrapper(url):
        start_time = time.time()
        result = func(url)
        end_time = time.time()
        finalresult = (end_time - start_time) * 1000
        print(f'Время выполнения:{finalresult}милисекунд')
        return wrapper
@validator
def open_url(url):
    webbrowser.open(url)
    open_url('https://www.google.com')