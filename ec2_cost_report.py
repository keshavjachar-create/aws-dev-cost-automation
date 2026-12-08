
import boto3
import csv

# Connect to AWS
ec2 = boto3.client("ec2", region_name="us-east-1")

# Reference hourly prices in USD
# These are illustrative estimates, not verified live prices.
prices = {
    "t2.micro": 0.0116,
    "t3.micro": 0.0104,
    "t3.small": 0.0209
}

# Get running EC2 instances, including all result pages
paginator = ec2.get_paginator("describe_instances")

pages = paginator.paginate(
    Filters=[
        {"Name": "instance-state-name", "Values": ["running"]}
    ]
)

total = 0
count = 0
priced_count = 0

# Create CSV report
with open("ec2_cost_report.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Instance ID",
        "Name",
        "Type",
        "Monthly Cost USD",
        "Price Status"
    ])

    # Check every page of AWS results
    for page in pages:
        for reservation in page["Reservations"]:
            for instance in reservation["Instances"]:

                tags = {}

                for tag in instance.get("Tags", []):
                    tags[tag["Key"]] = tag["Value"]

                # Select Dev instances
                if tags.get("Environment") == "Dev":

                    instance_id = instance["InstanceId"]
                    name = tags.get("Name", "N/A")
                    instance_type = instance["InstanceType"]

                    count = count + 1

                    # Calculate cost if price is available
                    if instance_type in prices:
                        cost = prices[instance_type] * 730
                        cost = round(cost, 2)

                        total = total + cost
                        priced_count = priced_count + 1
                        status = "Estimated"

                    else:
                        cost = "N/A"
                        status = "Price unavailable"

                    print(instance_id, name, instance_type, cost)

                    writer.writerow([
                        instance_id,
                        name,
                        instance_type,
                        cost,
                        status
                    ])

# Final summary
print("\n===== DEV COST SUMMARY =====")
print("Total Dev Instances:", count)
print("Instances with price estimates:", priced_count)
print("Estimated Monthly Cost: $", round(total, 2))
print("CSV report generated successfully!")
