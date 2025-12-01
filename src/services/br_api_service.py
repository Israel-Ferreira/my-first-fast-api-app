import httpx



async def get_holidays(year: int):
    async with httpx.AsyncClient() as client:
        url = f"https://brasilapi.com.br/api/feriados/v1/{year}"
        response = await client.get(url)

        print(response)
        return response.json()

async def list_banks():
    url = "https://brasilapi.com.br/api/banks/v1"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

        return response.json()