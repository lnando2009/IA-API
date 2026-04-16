from models.cachorro_models import cachorro  
from db import db  
import json
from flask import make_response, request


def get_cachorro():
    cachorro = cachorro.query.all()  
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de cachorro.',
            'dados': [cachorro.json() for cachorro in cachorro]  
        }, ensure_ascii=False, sort_keys=False)  
    )
    response.headers['Content-Type'] = 'application/json'  
    return response


def create_cachorro(cachorro_data):
    
    if not all(key in cachorro_data for key in ['nome', 'raca', 'idade']):
        response = make_response(
            json.dumps({'mensagem': 'Dados inválidos. nome, raca e idade são obrigatórios.'}, ensure_ascii=False),
            400  
        )
        response.headers['Content-Type'] = 'application/json'  
        return response
    
    
    novo_cachorro = cachorro(
        nome=cachorro_data['nome'],
        raca=cachorro_data['raca'],
        idade=cachorro_data['idade'],
    )
    
    db.session.add(novo_cachorro)  
    db.session.commit()
   
    response = make_response(
        json.dumps({
            'mensagem': 'cachorro cadastrado com sucesso.',
            'cachorro': novo_cachorro.json()  
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'  
    return response
