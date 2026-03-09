import asyncio
import time
from concurrent.futures import ThreadPoolExecutor

def stock_check(name):
    print(f"checking {name} of store...")
    time.sleep(3)
    return f"{name} stock: 42"

async def main():
    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor() as pool:
        result = await loop.run_in_executor(pool, stock_check, "Phone")
        print(result)


asyncio.run(main())