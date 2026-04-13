import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    user = event['user']
    query = event.get('queryStringParameters') or {}
    user_id = query.get('user_id')
    
    if user_id:
        # Get KPIs assigned to specific user
        res = execute("""
            SELECT ka.id, ka.baseline, ka.target, ka.period_start, ka.period_end,
                   k.name, k.description, k.formula, k.frequency, k.weightage,
                   kp.achieved, kp.difference, kp.status, kp.updated_at
            FROM kpi_assignments ka
            JOIN kpis k ON ka.kpi_id = k.id
            LEFT JOIN kpi_performance kp ON kp.assignment_id = ka.id
            WHERE ka.user_id = %s
            ORDER BY ka.period_end ASC
        """, [{'name': 'user_id', 'value': {'stringValue': user_id}}])
    else:
        # List all KPIs
        res = execute("""
            SELECT k.id, k.name, k.description, k.formula, k.frequency, k.weightage,
                   d.name as department
            FROM kpis k
            LEFT JOIN departments d ON k.department_id = d.id
            ORDER BY k.created_at DESC
        """)
    
    return success(row_to_dict(res.get('columnMetadata', []), res.get('records', [])))
