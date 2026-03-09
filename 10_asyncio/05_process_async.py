import asyncio
from concurrent.futures import ProcessPoolExecutor
import hashlib


def encrypt(data):
    hashedData = hashlib.sha256(data.encode())
    return f"{hashedData.hexdigest()}"



async def main():
    loop = asyncio.get_running_loop()
    with ProcessPoolExecutor() as pool:
       result = await loop.run_in_executor(pool, encrypt, "hello")
      
       print(result)
      

if __name__ == "__main__":
    asyncio.run(main())
