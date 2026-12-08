\# AWS Dev EC2 Cost Automation



\## 1. Project Overview



This project automates the process of identifying running Amazon EC2 instances in an AWS account, filtering instances using the `Environment=Dev` tag, and estimating their monthly compute cost.



The script is developed using Python 3 and the Boto3 AWS SDK.



\## 2. Project Objectives



\- Connect to AWS using configured credentials.

\- Retrieve running EC2 instances.

\- Filter instances tagged with `Environment=Dev`.

\- Estimate monthly EC2 compute costs.

\- Generate a CSV cost report.



\## 3. Technologies Used



\- AWS EC2

\- AWS CLI

\- Python 3

\- Boto3

\- CSV

\- Git and GitHub



\## 4. Project Files



| File | Description |

|---|---|

| `ec2\_cost\_report.py` | Main automation script |

| `check\_aws.py` | AWS connection verification |

| `ec2\_cost\_report.csv` | Generated cost report |

| `README.md` | Project documentation |



\## 5. Prerequisites



\- Python 3 installed

\- AWS CLI installed and configured

\- Valid AWS credentials with permission to describe EC2 instances

\- Boto3 Python library installed



Install Boto3:



```bash

pip install boto3

```



\## 6. How to Run



Activate the Python virtual environment and run:



```bash

python ec2\_cost\_report.py

```



The script retrieves running EC2 instances and filters them using the `Environment=Dev` tag.



\## 7. Cost Estimation



The script estimates monthly compute cost using:



\*\*Monthly Estimated Cost = Hourly Price × 730 Hours\*\*



The estimate uses predefined hourly prices for supported EC2 instance types.



These are approximate reference estimates, not actual AWS billing amounts. Actual charges may vary based on region, operating system, discounts, storage, data transfer, and other services.



\## 8. Output



The script generates:



`ec2\_cost\_report.csv`



The report contains:



\- Instance ID

\- Instance Name

\- Instance Type

\- Monthly Cost



If no running Dev instances are found, the CSV contains the column headings without instance records.



\## 9. Current Test Result



\- AWS connection: Successful

\- Running EC2 instances found: 0

\- Matching Dev instances: 0

\- CSV report generation: Successful



The test was performed in AWS account `951869163889`, region `us-east-1`.



\## 10. Security Considerations



\- AWS credentials are configured through the AWS CLI.

\- Credentials and secret keys must not be committed to Git.

\- The script uses read-only EC2 describe operations.



\## 11. Conclusion



This project demonstrates basic AWS automation using Python and Boto3. It helps identify running development EC2 instances and generate an estimated monthly compute cost report in CSV format.

