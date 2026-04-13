import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    query = event.get('queryStringParameters') or {}
    user_id = query.get('user_id')
    
    sql = """
        SELECT a.id, a.message, a.status, a.created_at,
               k.name as kri_name, u.name as user_name
        FROM alerts a
        LEFT JOIN kris k ON a.kri_id = k.id
        LEFT JOIN users u ON a.user_id = u.id
    """
    params = []
    if user_id:
        sql += " WHERE a.user_id = %s"
        params.append({'name': 'uid', 'value': {'stringValue': user_id}})
    sql += " ORDER BY a.created_at DESC"
    
    res = execute(sql, params if params else None)
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
