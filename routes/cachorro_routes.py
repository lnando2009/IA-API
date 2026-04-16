from flask import Blueprint, request  
from controllers.cachorro_controllers import get_cachorro, create_cachorro

cachorro_routes = Blueprint('cachorro_routes', __name__)  

@cachorro_routes.route('/cachorro', methods=['GET'])
def cachorro_get():
    return get_cachorro()

@cachorro_routes.route('/cachorro', methods=['POST'])
def cachorro_post():
    return create_cachorro(request.json)

