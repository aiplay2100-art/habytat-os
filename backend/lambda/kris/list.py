import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    res = execute("""
        SELECT k.id, k.name, k.threshold, k.condition, k.severity, d.name as department
        FROM kris k
        LEFT JOIN departments d ON k.department_id = d.id
    """)
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
