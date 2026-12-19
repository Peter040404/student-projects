# Serverless contact form
Portfolio reconstruction. Open [index.html](index.html) locally for a preview. The default form sends nothing. The Python Lambda validates JSON and writes a new item to DynamoDB through API Gateway. The SAM template grants only PutItem on the messages table and configures expiry after 30 days.

## Test locally
Use Python 3.12 with `python -m pip install boto3` and run `python -m unittest` in this folder. The DynamoDB boundary is mocked. Tests cover preflight, malformed input, extra fields, successful writes and a storage outage.

## Optional cloud setup
Cloud resources may incur charges. In a test account, validate the template with the AWS SAM CLI, run `sam build` and `sam deploy --guided`, and set SiteOrigin to the exact HTTPS origin of your static host, without a trailing slash. Set `endpoint` in index.html to the ContactUrl output. Publish only the HTML file to your static host. Use `sam delete` to clean up a test stack after review.

This example has no live endpoint. The origin check is a browser policy, not authentication. Add abuse controls, rate limits, monitoring and an appropriate privacy notice before accepting real submissions.
