# AWS Lambda Automation

Small serverless automation examples using AWS Lambda and Python.

## Example
A Python Lambda handler that validates an event and returns a structured response. The repository is organized to grow into scheduled automation, EventBridge triggers, and infrastructure-as-code deployments.

## Local checks
```bash
python -m unittest discover -s tests -v
```

## Deployment notes
Use an IAM execution role with minimum required permissions. Package dependencies deliberately, configure timeouts and memory, and send logs to CloudWatch. Deploy first to a non-production account.

## Author
Kedar Kulkarni · [GitHub](https://github.com/kedarkulkarni01)
