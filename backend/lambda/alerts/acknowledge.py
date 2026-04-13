import json
from shared.db import success, error, execute, row_to_dict, require_auth


@require_auth
def lambda_handler(event):
    alert_id = event.get('pathParameters', {}).get('id', '')
    execute("""
        UPDATE alerts SET status = 'acknowledged' WHERE id = %s
    """, [{'name': 'id', 'value': {'stringValue': alert_id}}])
    return success({'status': 'acknowledged'})
