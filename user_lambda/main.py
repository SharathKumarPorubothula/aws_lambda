from user_lambda.user_service import create_user

def lambda_handler(event, context):

    return create_user(event)