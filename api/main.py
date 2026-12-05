from fastapi import FastAPI, Query, HTTPException
from pathlib import Path
import json, math

app = FastAPI(title="Boundaries ERP API", version="3.0.0", description="ERP fictício e relacional da Boundaries LTDA para estudos de integração, dados e BI.")
DATA = Path(__file__).parent / "data"

def load(name):
    with open(DATA / name, encoding="utf-8") as f:
        return json.load(f)

def paginate(rows, pagina, registros_por_pagina):
    total=len(rows); pages=max(1,math.ceil(total/registros_por_pagina)); start=(pagina-1)*registros_por_pagina
    return {"pagina":pagina,"registros_por_pagina":registros_por_pagina,"total_de_paginas":pages,"total_de_registros":total,"registros":rows[start:start+registros_por_pagina] if 1<=pagina<=pages else []}

def page(name,pagina,rpp): return paginate(load(name),pagina,min(max(rpp,1),100))

def find(rows, path, value):
    for row in rows:
        cur=row
        for key in path: cur=cur.get(key,{}) if isinstance(cur,dict) else None
        if str(cur)==str(value): return row
    raise HTTPException(404,"Registro não encontrado")

@app.get("/")
def root(): return {"sistema":"Boundaries ERP","status":"online","versao":"3.0"}
@app.get("/api/v1/pedidos")
def pedidos(pagina:int=1,registros_por_pagina:int=20): return page("pedidos.json",pagina,registros_por_pagina)
@app.get("/api/v1/pedidos/{codigo_pedido}")
def pedido(codigo_pedido:int): return find(load("pedidos.json"),["cabecalho","codigo_pedido"],codigo_pedido)
@app.get("/api/v1/notas-fiscais")
def notas(pagina:int=1,registros_por_pagina:int=20): return page("notas_fiscais.json",pagina,registros_por_pagina)
@app.get("/api/v1/notas-fiscais/por-pedido/{codigo_pedido}")
def notas_pedido(codigo_pedido:int):
    rows=[r for r in load("notas_fiscais.json") if r["compl"]["nIdPedido"]==codigo_pedido]
    return {"codigo_pedido":codigo_pedido,"total_de_registros":len(rows),"registros":rows}
@app.get("/api/v1/notas-fiscais/{id_nf}")
def nota(id_nf:int): return find(load("notas_fiscais.json"),["compl","nIdNF"],id_nf)
@app.get("/api/v1/produtos")
def produtos(pagina:int=1,registros_por_pagina:int=50): return page("produtos.json",pagina,registros_por_pagina)
@app.get("/api/v1/produtos/{codigo_produto}")
def produto(codigo_produto:int): return find(load("produtos.json"),["codigo_produto"],codigo_produto)
@app.get("/api/v1/clientes")
def clientes(pagina:int=1,registros_por_pagina:int=50): return page("clientes.json",pagina,registros_por_pagina)
@app.get("/api/v1/clientes/{codigo_cliente}")
def cliente(codigo_cliente:int): return find(load("clientes.json"),["codigo_cliente"],codigo_cliente)
@app.get("/api/v1/transportadoras")
def transportadoras(pagina:int=1,registros_por_pagina:int=50): return page("transportadoras.json",pagina,registros_por_pagina)
@app.get("/api/v1/transportadoras/{codigo_transportadora}")
def transportadora(codigo_transportadora:int): return find(load("transportadoras.json"),["codigo_transportadora"],codigo_transportadora)
@app.get("/api/v1/projetos")
def projetos(pagina:int=1,registros_por_pagina:int=50): return page("projetos.json",pagina,registros_por_pagina)
@app.get("/api/v1/projetos/{codigo_projeto}")
def projeto(codigo_projeto:int): return find(load("projetos.json"),["codigo_projeto"],codigo_projeto)

@app.get("/api/v1/notas-fiscais-recebidas")
def notas_recebidas(pagina:int=1,registros_por_pagina:int=20): return page("notas_fiscais_recebidas.json",pagina,registros_por_pagina)
@app.get("/api/v1/notas-fiscais-recebidas/{id_nf}")
def nota_recebida(id_nf:int): return find(load("notas_fiscais_recebidas.json"),["compl","nIdNFRecebida"],id_nf)
@app.get("/api/v1/reembolsos")
def reembolsos(pagina:int=1,registros_por_pagina:int=20): return page("reembolsos.json",pagina,registros_por_pagina)
@app.get("/api/v1/reembolsos/{codigo_reembolso}")
def reembolso(codigo_reembolso:int): return find(load("reembolsos.json"),["codigo_reembolso"],codigo_reembolso)
@app.get("/api/v1/movimentacoes-estoque")
def movimentacoes(pagina:int=1,registros_por_pagina:int=50): return page("movimentacoes_estoque.json",pagina,registros_por_pagina)
@app.get("/api/v1/cupons")
def cupons(pagina:int=1,registros_por_pagina:int=50): return page("cupons.json",pagina,registros_por_pagina)
@app.get("/api/v1/tabelas-preco")
def tabelas_preco(pagina:int=1,registros_por_pagina:int=50): return page("tabelas_preco.json",pagina,registros_por_pagina)
