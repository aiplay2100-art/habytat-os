import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    body = json.loads(event.get('body', '{}'))
    
    res = execute("""
        INSERT INTO leads (name, phone, email, assigned_to, status, source, notes)
        VALUES (%s, %s, %s,
            (SELECT id FROM users WHERE email = %s),
            %s, %s, %s)
        RETURNING id, name, status
    """, [
        {'name': 'name', 'value': {'stringValue': body.get('name', '')}},
        {'name': 'phone', 'value': {'stringValue': body.get('phone', '')}},
        {'name': 'email', 'value': {'stringValue': body.get('email', '')}},
        {'name': 'assigned', 'value': {'stringValue': body.get('assigned_to', '')}},
        {'name': 'status', 'value': {'stringValue': body.get('status', 'new')}},
        {'name': 'source', 'value': {'stringValue': body.get('source', '')}},
        {'name': 'notes', 'value': {'stringValue': body.get('notes', '')}},
    ])
    return created(row_to_dict(res.get('columnMetadata', []), res.get('records', []))[0])
