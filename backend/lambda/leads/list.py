import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    res = execute("""
        SELECT l.id, l.name, l.phone, l.email, l.status, l.source, l.created_at, l.notes,
               u.name as assigned_to_name
        FROM leads l
        LEFT JOIN users u ON l.assigned_to = u.id
        ORDER BY l.created_at DESC
    """)
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
