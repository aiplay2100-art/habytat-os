import os
import json
import boto3
from functools import wraps
from datetime import datetime

rds = boto3.client('rds-data')

DATABASE = os.environ['DB_NAME']
ARN = os.environ['DB_ARN']
SECRET = os.environ['DB_SECRET']


def execute(sql, params=None, many=False):
    """Execute SQL and return results."""
    params = params or []
    extra = {'database': DATABASE, 'resourceArn': ARN, 'secretArn': SECRET}
    if many:
        return rds.batch_execute_statement(sql=sql, parameters=params, **extra)
    return rds.execute_statement(sql=sql, parameters=params, **extra)


def row_to_dict(columns, rows):
    if not rows:
        return []
    return [dict(zip([c['name'] for c in columns], r)) for r in rows]


def get_user_from_token(token):
    """Verify Cognito token and return user dict."""
    if not token:
        return None
    token = token.replace('Bearer ', '')
    cognito = boto3.client('cognito-idp')
    try:
        user = cognito.get_user(AccessToken=token)
        email = next(a['Value'] for a in user['UserAttributes'] if a['Name'] == 'email')
        name = next((a['Value'] for a in user['UserAttributes'] if a['Name'] == 'name'), email)
        return {'email': email, 'name': name}
    except:
        return None


def require_auth(func):
    @wraps(func)
    def wrapper(event, *args, **kwargs):
        token = event.get('headers', {}).get('Authorization', '')
        user = get_user_from_token(token)
        if not user:
            return {'statusCode': 401, 'body': json.dumps({'error': 'Unauthorized'})}
        event['user'] = user
        return func(event, *args, **kwargs)
    return wrapper


def success(body):
    return {'statusCode': 200, 'body': json.dumps(body)}


def created(body):
    return {'statusCode': 201, 'body': json.dumps(body)}


def error(code, message):
    return {'statusCode': code, 'body': json.dumps({'error': message})}
