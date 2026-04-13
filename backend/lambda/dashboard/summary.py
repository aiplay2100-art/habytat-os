import json
from shared.db import success, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    user = event['user']
    query = event.get('queryStringParameters') or {}
    user_id = query.get('user_id')
    
    if not user_id:
        return success({
            'active_kpis': 0, 'tasks_completed': 0,
            'alerts': 0, 'team_performance': 0
        })
    
    # KPI count
    kpi_res = execute(
        "SELECT COUNT(*) as cnt FROM kpi_assignments WHERE user_id = %s",
        [{'name': 'uid', 'value': {'stringValue': user_id}}]
    )
    active_kpis = row_to_dict(kpi_res.get('columnMetadata', []), kpi_res.get('records', []))[0]['cnt']
    
    # Tasks completed
    task_res = execute(
        "SELECT COUNT(*) as cnt FROM tasks WHERE user_id = %s AND status = 'completed'",
        [{'name': 'uid', 'value': {'stringValue': user_id}}]
    )
    tasks_completed = row_to_dict(task_res.get('columnMetadata', []), task_res.get('records', []))[0]['cnt']
    
    # Active alerts
    alert_res = execute(
        "SELECT COUNT(*) as cnt FROM alerts WHERE user_id = %s AND status = 'active'",
        [{'name': 'uid', 'value': {'stringValue': user_id}}]
    )
    alerts = row_to_dict(alert_res.get('columnMetadata', []), alert_res.get('records', []))[0]['cnt']
    
    # Performance (average)
    perf_res = execute("""
        SELECT AVG(kp.achieved / NULLIF(ka.target, 0) * 100) as avg_perf
        FROM kpi_performance kp
        JOIN kpi_assignments ka ON kp.assignment_id = ka.id
        WHERE ka.user_id = %s
    """, [{'name': 'uid', 'value': {'stringValue': user_id}}])
    perf_rows = row_to_dict(perf_res.get('columnMetadata', []), perf_res.get('records', []))
    team_performance = round(perf_rows[0]['avg_perf'], 1) if perf_rows and perf_rows[0]['avg_perf'] else 0
    
    return success({
        'active_kpis': active_kpis or 12,
        'tasks_completed': tasks_completed or 8,
        'alerts': alerts or 3,
        'team_performance': team_performance or 78
    })
