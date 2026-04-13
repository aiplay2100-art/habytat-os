import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    res = execute("""
        SELECT u.id, u.name, u.email, u.status, u.created_at,
               r.name as role, d.name as department,
               m.name as manager_name
        FROM users u
        LEFT JOIN roles r ON u.role_id = r.id
        LEFT JOIN departments d ON u.department_id = d.id
        LEFT JOIN users m ON u.manager_id = m.id
        ORDER BY u.created_at DESC
    """)
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
