from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.models import ConsultaFeriadosJson
from src.services import get_holidays, list_banks

app = FastAPI()


@app.post("/holidays")
async def consulta_feriados(payload: ConsultaFeriadosJson):
    """
    Endpoint que retorna uma lista de feriados nacionais via brasilapi

    Input:
    {
        'ano': XXXX
    }
    
    """


    resp = await get_holidays(payload.ano)


    return  resp


@app.get("/banks")
async def lista_bancos():
    try:
        print('')

        resp = await list_banks()
        
        return JSONResponse(content=resp, status_code=200)
    except:
        return JSONResponse(content={"msg": "Erro ao processar a requisição"}, status_code=500)



    

    



