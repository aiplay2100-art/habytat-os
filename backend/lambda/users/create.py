import json
from shared.db import success, error, execute, require_auth


@require_auth
def lambda_handler(event):
    body = json.loads(event.get('body', '{}'))
    
    res = execute("""
        INSERT INTO users (name, email, role_id, department_id, manager_id, status)
        VALUES (%s, %s, 
            (SELECT id FROM roles WHERE name = %s),
            (SELECT id FROM departments WHERE name = %s),
            (SELECT id FROM users WHERE email = %s),
            %s)
        RETURNING id, name, email, status
    """, [
        {'name': 'name', 'value': {'stringValue': body['name']}},
        {'name': 'email', 'value': {'stringValue': body['email']}},
        {'name': 'role', 'value': {'stringValue': body.get('role', 'executive')}},
        {'name': 'department', 'value': {'stringValue': body.get('department', 'Sales')}},
        {'name': 'manager', 'value': {'stringValue': body.get('manager_email', '')}},
        {'name': 'status', 'value': {'booleanValue': body.get('status', True)}},
    ])
    return created(row_to_dict(res.get('columnMetadata', []), res.get('records', []))[0])
