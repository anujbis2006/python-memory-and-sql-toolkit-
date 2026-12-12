# supppose we have to build an ecommerce website 

import asyncio
async def get_product():
    await asyncio.sleep(2)
    return ("product :" "Mobile")

async def check_inventory():
    await asyncio.sleep(1)
    return ("Inventory :" "Available")

async def get_recommendations():
    await asyncio.sleep(3)
    return {"recommended": ["Mouse", "Keyboard"]}

async def product_page():
    product, inventory, recommendations = await asyncio.gather(
        get_product(),
        check_inventory(),
        get_recommendations()
    )
    return {
        "product": product,
        "inventory": inventory,
        "recommendations": recommendations
    }
async def main():
    result = await product_page()
    print(result)


asyncio.run(main())

# Output:
# {'product': 'product :Mobile', 'inventory': 'Inventory :Available', 
# 'recommendations': {'recommended': ['Mouse', 'Keyboard']}}