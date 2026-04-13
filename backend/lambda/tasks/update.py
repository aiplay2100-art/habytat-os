import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    task_id = event.get('pathParameters', {}).get('id', '')
    body = json.loads(event.get('body', '{}'))
    
    res = execute("""
        UPDATE tasks SET status = %s, title = COALESCE(NULLIF(%s, ''), title)
        WHERE id = %s
        RETURNING id, title, status
    """, [
        {'name': 'status', 'value': {'stringValue': body.get('status', '')}},
        {'name': 'title', 'value': {'stringValue': body.get('title', '')}},
        {'name': 'tid', 'value': {'stringValue': task_id}},
    ])
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', []))[0])
