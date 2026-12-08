
import boto3

# Connect to AWS
session = boto3.Session(region_name="us-east-1")

# Verify AWS identity
sts = session.client("sts")
identity = sts.get_caller_identity()

print("AWS Connection Successful!")
print("Account ID:", identity["Account"])
print("IAM User:", identity["Arn"])

# Connect to EC2
ec2 = session.client("ec2")

response = ec2.describe_instances(
    Filters=[
        {
            "Name": "instance-state-name",
            "Values": ["running"]
        }
    ]
)

print("\nRunning EC2 Instances:")

count = 0

for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:
        count += 1

        tags = {
            tag["Key"]: tag["Value"]
            for tag in instance.get("Tags", [])
        }

        print("-----------------------------")
        print("Instance ID:", instance["InstanceId"])
        print("Instance Type:", instance["InstanceType"])
        print("Instance Name:", tags.get("Name", "N/A"))
        print("Environment:", tags.get("Environment", "N/A"))
        print("All Tags:", tags)

print("-----------------------------")
print("Total Running Instances:", count)
