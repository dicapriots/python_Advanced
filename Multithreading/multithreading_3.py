from threading import Thread
import time

def download(file): 
    start = time.perf_counter()
    print(f"Started to download {file}")
    time.sleep(0.5)
    print(f"Download completed {file}")
    end = time.perf_counter()
    print(f"download taken = {end-start:2f}")


files = ["dc.mp3","image.png","orders.csv"]

threads = []

for file in files:
    t = Thread(target=download,args=(file,))
    threads.append(t)

start = time.perf_counter()

for t in threads:
    t.start()

for t in threads:
    t.join()

end  = time.perf_counter()
print(f"The threads completed in {end-start}")

