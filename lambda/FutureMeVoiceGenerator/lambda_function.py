import boto3

polly = boto3.client('polly')
s3 = boto3.client('s3')

BUCKET_NAME = "future-me-audio-bucket-81226"

def lambda_handler(event, context):

    message = """
    Hey Future Me,
    I am proud of you.
    Keep believing in yourself.
    Your hard work is paying off.
    """

    response = polly.synthesize_speech(
        Text=message,
        OutputFormat='mp3',
        VoiceId='Joanna'
    )

    audio = response['AudioStream'].read()

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key='future-message.mp3',
        Body=audio
    )

    return {
        'statusCode': 200,
        'body': 'Audio Generated Successfully'
    }