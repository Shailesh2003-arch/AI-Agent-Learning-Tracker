import asyncio
import time

def greet():
    print("This is a synchronous function")
    time.sleep(1)
    return f"Hello! Good Morning!"


async def main():
    # sync_result = greet()
    # print(sync_result)

    loop = asyncio.get_running_loop()
    future = loop.create_future()
    print(f"Empty Future:{future}")
    print(type(future))

    future.set_result("Future Result:Test")
    future_result = await future
    print(future_result)

if __name__ == "__main__":
    asyncio.run(main())