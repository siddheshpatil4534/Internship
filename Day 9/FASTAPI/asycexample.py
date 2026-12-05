import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(5)
    print("Task 1 Finished")


async def task2():
    print("Task 2 startd ")
    await asyncio.sleep(1)
    print("Task 2 finished")

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())