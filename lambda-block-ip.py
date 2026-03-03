import json
import boto3

ec2 = boto3.client('ec2')

# Replace with your actual Security Group ID
SECURITY_GROUP_ID = "sg-0xxxxxxxxxx"

def lambda_handler(event, context):
    print("Received event:", json.dumps(event))

    try:
        message = event['Records'][0]['Sns']['Message']
    except Exception as e:
        print("SNS message not found:", str(e))
        return

    ip_address = None

    # Extract IP from alarm message
    words = message.split()
    for word in words:
        if "." in word and "/" not
        # basic check for IPv4
        parts = word.split(".")
        if len(parts) == 4:
            ip_address = word.strip()
            break

    if not ip_address:
        print("No valid IP address found in alarm message.")
        return

    print(f"Blocking IP: {ip_address}")

    try:
        ec2.authorize_security_group_ingress(
            GroupId=SECURITY_GROUP_ID,
            IpProtocol="tcp",
            FromPort=22,
            ToPort=22,
            CidrIp=f"{ip_address}/32"
        )
        print(f"Successfully blocked {ip_address}")
    except Exception as e:
        print("Error updating security group:", str(e))
