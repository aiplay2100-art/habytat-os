import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    query = event.get('queryStringParameters') or {}
    user_id = query.get('user_id')
    
    if user_id:
        res = execute("""
            SELECT t.id, t.title, t.status, t.due_date, t.created_at,
                   k.name as kpi_name
            FROM tasks t
            LEFT JOIN kpis k ON t.kpi_id = k.id
            WHERE t.user_id = %s
            ORDER BY t.due_date ASC NULLS LAST
        """, [{'name': 'uid', 'value': {'stringValue': user_id}}])
    else:
        res = execute("""
            SELECT t.id, t.title, t.status, t.due_date, t.created_at,
                   u.name as user_name, k.name as kpi_name
            FROM tasks t
            LEFT JOIN users u ON t.user_id = u.id
            LEFT JOIN kpis k ON t.kpi_id = k.id
            ORDER BY t.due_date ASC NULLS LAST
        """)
    
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
