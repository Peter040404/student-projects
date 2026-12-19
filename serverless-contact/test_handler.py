import base64
import json
import unittest
from unittest.mock import patch
from botocore.exceptions import ClientError
from handler import handler


@patch.dict('os.environ', SITE_ORIGIN='https://example.org', TABLE_NAME='demo')
@patch('handler.boto3.resource')
class ContactTests(unittest.TestCase):
    def setUp(self):
        self.event = {'httpMethod': 'POST',
                      'headers': {'Origin': 'https://example.org', 'Content-Type': 'application/json'},
                      'body': json.dumps({'name': ' Demo ', 'email': 'test@example.org',
                                          'message': 'Hello', 'extra': 'ignore'})}

    def test_valid(self, db):
        result = handler(self.event, None)
        self.assertEqual(result['statusCode'], 201)
        saved = db.return_value.Table.return_value.put_item.call_args.kwargs['Item']
        self.assertNotIn('extra', saved)
        self.assertEqual(saved['name'], 'Demo')
        self.assertEqual(saved['expiresAt'] - saved['createdAt'], 2592000)

    def test_invalid(self, db):
        for raw in ['{', '[]', '{}', '{"name":true}', '{"name":"x","email":"bad","message":"y"}']:
            self.assertEqual(handler(dict(self.event, body=raw), None)['statusCode'], 400)
        self.assertEqual(handler(dict(self.event, body='x'*17000), None)['statusCode'], 413)
        db.assert_not_called()

    def test_cors(self, db):
        self.assertEqual(handler(dict(self.event, httpMethod='OPTIONS'), None)['statusCode'], 204)
        self.assertEqual(handler(dict(self.event, headers={}), None)['statusCode'], 403)
        db.assert_not_called()

    def test_failure(self, db):
        db.return_value.Table.return_value.put_item.side_effect = ClientError(
            {'Error': {'Code': 'ThrottlingException', 'Message': 'private'}}, 'PutItem')
        encoded = base64.b64encode(self.event['body'].encode()).decode()
        result = handler(dict(self.event, body=encoded, isBase64Encoded=True), None)
        self.assertEqual(result['statusCode'], 503)
        self.assertNotIn('private', result['body'])
