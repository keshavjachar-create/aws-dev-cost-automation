\# AWS Dev EC2 Cost Automation



\## 1. Project Overview



This project automates the identification of running Amazon EC2 instances in an AWS account, filters instances using the `Environment=Dev` tag, and generates an estimated monthly compute cost report.



The solution is developed using Python 3 and the Boto3 AWS SDK.



\## 2. Project Objectives



\- Connect to AWS using configured credentials.

\- Retrieve running EC2 instances.

\- Retrieve all result pages using AWS pagination.

\- Filter instances tagged with `Environment=Dev`.

\- Estimate monthly EC2 compute costs for supported instance types.

\- Identify instances without configured reference prices.

\- Generate a CSV cost report.



\## 3. Technologies Used



\- Amazon EC2

\- AWS CLI

\- Python 3

\- Boto3

\- CSV

\- Git and GitHub



\## 4. Project Files



| File | Description |

|---|---|

| `ec2\_cost\_report.py` | Main EC2 cost automation script |

| `check\_aws.py` | AWS connection verification |

| `requirements.txt` | Python dependencies |

| `.gitignore` | Excludes unnecessary and sensitive files |

| `README.md` | Project documentation |

| `ec2\_cost\_report.csv` | Generated cost report (local output) |



\## 5. Prerequisites



\- Python 3 installed

\- AWS CLI installed and configured

\- Valid AWS credentials

\- Permission to describe EC2 instances

\- Boto3 library installed



Install dependencies:



```bash

pip install -r requirements.txt

```



\## 6. AWS Configuration



The current project configuration uses:



\- AWS Region: `us-east-1`

\- AWS Service: EC2

\- Instance State: Running

\- Environment Tag: `Environment=Dev`



The AWS account and tag convention must be confirmed with the project mentor before using this script against an official development environment.



\## 7. How to Run



Activate the Python virtual environment.



Run the automation script:



```bash

python ec2\_cost\_report.py

```



The script retrieves running EC2 instances, processes all result pages, filters Dev instances, estimates costs where reference prices are available, and generates a CSV report.



\## 8. Cost Estimation Method



The script uses the following formula:



\*\*Estimated Monthly Cost = Hourly Reference Price × 730 Hours\*\*



Currently configured reference prices:



| Instance Type | Hourly Reference Price (USD) |

|---|---:|

| `t2.micro` | 0.0116 |

| `t3.micro` | 0.0104 |

| `t3.small` | 0.0209 |



These values are illustrative reference estimates and have not been verified against live AWS pricing for the selected region and instance configuration.



The estimate is not an actual AWS bill. It excludes storage, data transfer, taxes, applicable discounts, and other charges.



Unsupported instance types are included in the CSV with `N/A` for the monthly cost and `Price unavailable` as their status.



\## 9. Output Report



The script generates:



`ec2\_cost\_report.csv`



The CSV report contains:



\- Instance ID

\- Instance Name

\- Instance Type

\- Monthly Cost USD

\- Price Status



The terminal summary displays:



\- Total Dev Instances

\- Instances with price estimates

\- Estimated Monthly Cost



If no matching running Dev instances are found, the CSV contains only its column headings.



\## 10. Test Results



The script was executed successfully using the configured AWS credentials.



| Test | Result |

|---|---|

| AWS connection | Successful |

| EC2 API request | Successful |

| Pagination implementation | Implemented |

| Dev tag filtering | Executed |

| Cost calculation | Executed |

| CSV report generation | Successful |



Observed test output:



```text

===== DEV COST SUMMARY =====

Total Dev Instances: 0

Instances with price estimates: 0

Estimated Monthly Cost: $ 0

CSV report generated successfully!

```



No running EC2 instances matching the configured Dev tag were found during this test.



Test environment:

\- AWS Account: `951869163889`

\- Region: `us-east-1`



\## 11. Security Considerations



\- AWS credentials are configured through the AWS CLI.

\- AWS credentials and secret keys are not stored in the source code.

\- Credentials and local virtual environment files are excluded from Git.

\- The script uses EC2 describe operations and does not modify AWS resources.



\## 12. Future Improvements



\- Retrieve verified regional EC2 pricing instead of relying on hardcoded reference values.

\- Support multiple AWS regions.

\- Add additional EC2 instance types.

\- Export reports with timestamps.

\- Integrate actual billing information through AWS Cost Explorer where authorized.



\## 13. Conclusion



This project demonstrates AWS automation using Python 3, Boto3, and Git. It identifies running development EC2 instances, filters resources using tags, estimates monthly compute costs for supported instance types, and generates a structured CSV report.

