from flask import request

def get_attacker_ip():
    return request.remote_addr