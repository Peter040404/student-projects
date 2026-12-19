"""API Gateway REST proxy for a single-origin contact form."""
import base64
import binascii
import json
import os
import re
import time
import uuid
import boto3
from botocore.exceptions import BotoCoreError, ClientError


def handler(event, context):
    origin = os.environ['SITE_ORIGIN']
    headers = {'Content-Type': 'application/json', 'Access-Control-Allow-Origin': origin,
               'Access-Control-Allow-Methods': 'POST,OPTIONS',
               'Access-Control-Allow-Headers': 'Content-Type'}

    def respond(status, message):
        return {'statusCode': status, 'headers': headers,
                'body': json.dumps({'message': message}) if status != 204 else ''}

    request = {k.lower(): v for k, v in (event.get('headers') or {}).items()}
    if request.get('origin') != origin:
        return respond(403, 'Origin not allowed')
    if event.get('httpMethod') == 'OPTIONS':
        return respond(204, '')
    if event.get('httpMethod') != 'POST':
        return respond(405, 'Use POST')
    if request.get('content-type', '').split(';')[0].strip().lower() != 'application/json':
        return respond(415, 'Send JSON')
    raw = event.get('body') or ''
    if not isinstance(raw, str) or len(raw) > 16384:
        return respond(413, 'Request too large')
    try:
        if event.get('isBase64Encoded'):
            raw = base64.b64decode(raw, validate=True).decode()
        data = json.loads(raw)
    except (ValueError, binascii.Error, RecursionError):
        return respond(400, 'Malformed JSON')
    if not isinstance(data, dict):
        return respond(400, 'Expected an object')
    fields = {}
    for key, maximum in [('name', 80), ('email', 254), ('message', 2000)]:
        value = data.get(key)
        if not isinstance(value, str) or not 1 <= len(value.strip()) <= maximum:
            return respond(400, 'Invalid ' + key)
        fields[key] = value.strip()
    if not re.fullmatch(r'[^@\s]+@[^@\s]+\.[^@\s]+', fields['email']):
        return respond(400, 'Invalid email')
    now = int(time.time())
    item = dict(fields, id=str(uuid.uuid4()), createdAt=now, expiresAt=now + 30 * 86400)
    try:
        table = boto3.resource('dynamodb').Table(os.environ['TABLE_NAME'])
        table.put_item(Item=item, ConditionExpression='attribute_not_exists(id)')
    except (BotoCoreError, ClientError):
        return respond(503, 'Storage unavailable')
    return respond(201, 'Message received')
