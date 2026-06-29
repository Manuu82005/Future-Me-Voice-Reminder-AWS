import boto3

sns = boto3.client('sns')

def lambda_handler(event, context):

    sns.publish(
        TopicArn= "YOUR_SNS_TOPIC_ARN",
        Subject="Future Me Reminder",
        Message="Your Future Me reminder is ready! Check your audio message."
    )

    return {
        'statusCode': 200,
        'body': 'Notification Sent'
    }