import time
import asyncio

def make_toast():
    print("Toast started....")
    time.sleep(3)
    print("Toast ready...")


def fry_eggs():
    print("Eggs started....")
    time.sleep(2)
    print("Eggs ready...")

start = time.perf_counter()
make_toast()
fry_eggs()
print(f"Total: {time.perf_counter() - start:.1f}s")

print("*" * 50)

async def make_toast():
    print("Toast started....")
    await asyncio.sleep(3)
    print("Toast ready...")


async def fry_eggs():
    print("Eggs started....")
    await asyncio.sleep(2)
    print("Eggs ready...")

async def main():
    start = time.perf_counter()
    await asyncio.gather(make_toast(), fry_eggs())
    print(f"Total: {time.perf_counter() - start:.1f}s") 

asyncio.run(main())