import requests
import os
import json
import base64
from flask import current_app

wf_token = os.environ['alloy_wf_token']
wf_secret = os.environ['alloy_wf_secret']

auth = f'{wf_token}:{wf_secret}'
auth_bytes = auth.encode('utf-8')
encoded_auth = base64.b64encode(auth_bytes)
encoded_auth_string = encoded_auth.decode('utf-8')

headers = {
    'accept': 'application/json',
    'authorization': f'Basic {encoded_auth_string}'
}

def submit_eval(headers, payload):
    try:
        url = 'https://sandbox.alloy.co/v1/evaluations/'
        r = requests.post(url, headers=headers, json=payload)
        r.raise_for_status()
        outcome = r.json()['summary']['outcome']
        eval_token = r.json()['evaluation_token']
        print('eval token: ', eval_token)
        return outcome
    except requests.exceptions.RequestException as e:
        print(e)
        print(r.text)
        current_app.logger.exception("Failed to call evaluation API")
        outcome = 'Error'
        return outcome
        