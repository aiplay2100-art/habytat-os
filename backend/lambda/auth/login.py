import json, boto3, os, hashlib
from shared.db import success, error, execute, row_to_dict

cognito = boto3.client('cognito-idp')
CLIENT_ID = os.environ['COGNITO_CLIENT_ID']
USER_POOL_ID = os.environ['COGNITO_USER_POOL_ID']


def lambda_handler(event):
    body = json.loads(event.get('body', '{}'))
    email = body.get('email', '').lower().strip()
    password = body.get('password', '')
    name = body.get('name', '')

    path = event.get('path', '')

    try:
        if 'register' in path:
            # Sign up
            cognito.sign_up(
                ClientId=CLIENT_ID,
                Username=email,
                Password=password,
                UserAttributes=[
                    {'Name': 'email', 'Value': email},
                    {'Name': 'name', 'Value': name or email},
                ]
            )
            return {'statusCode': 201, 'body': json.dumps({'message': 'User registered. Please confirm via email.'})}

        elif 'login' in path or path == '/auth':
            # Login
            resp = cognito.initiate_auth(
                ClientId=CLIENT_ID,
                AuthFlow='USER_PASSWORD_AUTH',
                AuthParameters={'USERNAME': email, 'PASSWORD': password}
            )
            token = resp['AuthenticationResult']['AccessToken']
            
            # Get or create user in RDS
            res = execute(
                "SELECT id, name, email, role, department_id FROM users WHERE email = %s",
                [{'name': 'email', 'value': {'stringValue': email}}]
            )
            cols = res.get('columnMetadata', [])
            rows = res.get('records', [])
            user = row_to_dict(cols, rows)[0] if rows else {'name': email, 'email': email, 'role': 'executive', 'department_id': None}
            
            return {
                'statusCode': 200,
                'body': json.dumps({
                    'token': token,
                    'user': user
                })
            }

    except cognito.exceptions.UserNotConfirmedException:
        return error(400, 'Email not confirmed')
    except cognito.exceptions.InvalidPasswordException as e:
        return error(400, 'Invalid password')
    except cognito.exceptions.UserNotFoundException:
        return error(404, 'User not found')
    except Exception as e:
        return error(500, str(e))
