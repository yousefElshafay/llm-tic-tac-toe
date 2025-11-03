# Tech-Tac-Toe Challenge

## Dependencies
Create a virtual environment and install the following dependencies:
```
pip install python-dotenv boto3
```
You will receive a `.env` file that would give you the necessary means to use a Claude model from AWS Bedrock. Add this file to the root of your project and load the environment variables:
```python
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# AWS credentials and configuration
AWS_ACCESS_KEY_ID = os.getenv('AWS_ACCESS_KEY_ID')
# load other environment variables here
```

Initialize a Bedrock client:
```python
import boto3

bedrock = boto3.client(
    service_name='bedrock-runtime',
    region_name=AWS_REGION,
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY
)
```

Read the [official documentation](https://docs.anthropic.com/en/api/claude-on-amazon-bedrock) on using Boto3 for more information.

## Note:
Do not share the .env file with anyone, as it contains sensitive information. Please be aware that there are limits on the usage of the Claude model. Use it only for the purpose of this assignment.