
import boto3
import csv

# Connect to AWS
ec2 = boto3.client("ec2", region_name="us-east-1")

# Hourly prices in USD (reference estimates)
prices = {
    "t2.micro": 0.0116,
    "t3.micro": 0.0104,
    "t3.small": 0.0209
}

# Get running EC2 instances
response = ec2.describe_instances(
    Filters=[
        {"Name": "instance-state-name", "Values": ["running"]}
    ]
)

total = 0
count = 0

# Create CSV file
file = open("ec2_cost_report.csv", "w", newline="")
writer = csv.writer(file)

writer.writerow(["Instance ID", "Name", "Type", "Monthly Cost"])

# Check each instance
for reservation in response["Reservations"]:
    for instance in reservation["Instances"]:

        tags = {}

        for tag in instance.get("Tags", []):
            tags[tag["Key"]] = tag["Value"]

        # Select Dev instances
        if tags.get("Environment") == "Dev":

            instance_id = instance["InstanceId"]
            name = tags.get("Name", "N/A")
            instance_type = instance["InstanceType"]

            # Calculate cost
            if instance_type in prices:
                cost = prices[instance_type] * 730
                total = total + cost

                print(instance_id, name, instance_type, round(cost, 2))

                writer.writerow([
                    instance_id,
                    name,
                    instance_type,
                    round(cost, 2)
                ])

            else:
                print("Price unavailable:", instance_type)

            count = count + 1

# Close CSV file
file.close()

# Final summary
print("\n===== DEV COST SUMMARY =====")
print("Total Dev Instances:", count)
print("Estimated Monthly Cost: $", round(total, 2))
print("CSV report generated!")
