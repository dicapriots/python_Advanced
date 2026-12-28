import asyncio
import time

async def main():
    print("Task 1 is completed")
    await asyncio.sleep(3)
    print("Task 2 is completed")


main()