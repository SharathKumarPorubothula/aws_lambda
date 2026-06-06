def lambda_handler(event, context):

    print("Hello AWS Lambda")

    return {
        "statusCode": 200,
        "body": "Hello Sharath from AWS Lambda"
    }