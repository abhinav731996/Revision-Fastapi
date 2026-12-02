# Q5. Async/Await
# Ek asynchronous function fetch_employee(employee_id) create karo.
# - Function async def se define ho.
# - await asyncio.sleep(2) use karo.
# - Employee ID aur name return karo.
# - asyncio.run() se execute karo.
# Bonus: Do employees ko asyncio.gather() se concurrently fetch karo.

import asyncio

async def fetch_employee(employee_id):
    print(f"Fetching employee {employee_id}")
    await asyncio.sleep(2)

    return{
        "id" : employee_id,
        "name" : f"Employee {employee_id}"
    }

async def main():
    employees = await asyncio.gather(
        fetch_employee(1),
        fetch_employee(2),
        fetch_employee(3)
    )
    for employee in employees:
        print(employee)

asyncio.run(main())

