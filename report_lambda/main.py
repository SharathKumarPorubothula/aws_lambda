from report_lambda.report_service import generate_report

def lambda_handler(event, context):

    return generate_report(event)