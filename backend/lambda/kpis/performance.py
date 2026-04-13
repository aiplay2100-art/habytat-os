import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    body = json.loads(event.get('body', '{}'))
    assignment_id = event.get('pathParameters', {}).get('id', '')
    achieved = float(body.get('achieved', 0))
    
    # Get target
    res = execute(
        "SELECT target, kpi_id FROM kpi_assignments WHERE id = %s",
        [{'name': 'id', 'value': {'stringValue': assignment_id}}]
    )
    rows = row_to_dict(res.get('columnMetadata', []), res.get('records', []))
    if not rows:
        return error(404, 'Assignment not found')
    
    target = float(rows[0]['target'])
    difference = achieved - target
    pct = (achieved / target * 100) if target > 0 else 0
    
    if pct >= 100:
        status = 'achieved'
    elif pct >= 75:
        status = 'on_track'
    elif pct >= 50:
        status = 'at_risk'
    else:
        status = 'off_track'
    
    execute("""
        INSERT INTO kpi_performance (assignment_id, achieved, difference, status)
        VALUES (%s, %s, %s, %s)
    """, [
        {'name': 'aid', 'value': {'stringValue': assignment_id}},
        {'name': 'ach', 'value': {'doubleValue': achieved}},
        {'name': 'diff', 'value': {'doubleValue': difference}},
        {'name': 'status', 'value': {'stringValue': status}},
    ])
    
    return success({'achieved': achieved, 'difference': difference, 'status': status})
