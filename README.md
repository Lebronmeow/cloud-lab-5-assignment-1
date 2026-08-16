
# Cloud Computing Lab 5 – Assignment 1
## AWS DynamoDB CRUD Application

This project demonstrates the deployment of a Flask web application on an Amazon EC2 instance and its integration with Amazon DynamoDB.

The application implements all four CRUD operations:

- Create
- Read
- Update
- Delete

The EC2 instance accesses DynamoDB using an AWS IAM role instead of storing AWS access keys inside the application.

---

## Architecture

```text
                         Internet
                            |
                            |
                     Amazon EC2 Instance
                         Ubuntu
                            |
                            |
                    Flask Web Application
                            |
                            |
                     AWS IAM Role
              gitea-lab5-dynamodb-role
                            |
                            |
                    Amazon DynamoDB
                    gitea-lab5-crud
```

---

## AWS Services Used

| Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Flask web application |
| Amazon DynamoDB | Stores application data |
| AWS IAM | Provides permission for EC2 to access DynamoDB |
| Amazon VPC | Provides networking for the EC2 instance and AWS resources |

---

## Application Details

### EC2

The Flask application is deployed on an Ubuntu EC2 instance.

- **Application URL:** http://13.200.229.47
- **AWS Region:** ap-south-1

### DynamoDB

- **Table Name:** `gitea-lab5-crud`
- **Region:** ap-south-1
- **Partition Key:** `id`
- **Attribute Type:** String
- **Billing Mode:** PAY_PER_REQUEST

The DynamoDB table was verified to be in the `ACTIVE` state.

### IAM Configuration

The EC2 instance uses the following IAM role:

- `gitea-lab5-dynamodb-role`

The application accesses DynamoDB through this EC2 IAM role. No AWS access keys or secret keys are hardcoded in the application.

The IAM role was verified from the EC2 instance using:

```bash
aws sts get-caller-identity
```

The returned identity confirmed that the EC2 instance was using `gitea-lab5-dynamodb-role`.

---

## Project Structure

```text
cloud-lab-5-assignment-1/
│
├── app.py
│
└── templates/
    └── index.html
```

- **app.py** — The Flask backend handles requests from the web application and performs operations on the DynamoDB table using Boto3.
- **templates/index.html** — The HTML frontend provides the user interface for interacting with the CRUD application.

---

## CRUD Operations

### 1. Create
Adds a new record to the DynamoDB table. A user enters the required information through the web application and submits the form. The application sends the data to DynamoDB and creates a new item.

### 2. Read
Retrieves records from the DynamoDB table. The stored records are displayed through the Flask web application.

DynamoDB records can also be verified using:

```bash
aws dynamodb scan \
--table-name gitea-lab5-crud \
--region ap-south-1
```

### 3. Update
Modifies an existing DynamoDB item. The user provides the item ID and updated values through the web application, and the application updates the corresponding DynamoDB record.

### 4. Delete
Removes an existing item from DynamoDB. The user selects the item and performs the Delete operation through the application. The deleted item is removed from the DynamoDB table.

---

## DynamoDB Verification

The DynamoDB table was verified using the AWS CLI.

**Describe Table**

```bash
aws dynamodb describe-table \
--table-name gitea-lab5-crud \
--region ap-south-1
```

The table was confirmed to have `TableStatus: ACTIVE`.

**Scan Table**

```bash
aws dynamodb scan \
--table-name gitea-lab5-crud \
--region ap-south-1
```

This command was used to verify the items stored in the table.

---

## Security

The application follows the required DynamoDB security approach. Instead of placing AWS credentials inside the source code, the EC2 instance uses an IAM role:

```text
EC2
 |
 +-- IAM Role
       |
       +-- DynamoDB permissions
```

This prevents the application source code from containing permanent AWS access keys.

---

## Technologies Used

- Amazon EC2
- Amazon DynamoDB
- AWS IAM
- Ubuntu
- Python
- Flask
- Boto3
- HTML
- CSS
- Git
- GitHub

---

## Testing

The application was tested from the EC2-hosted web application. The following operations were verified:

| Operation | Status |
|---|---|
| Create | ✅ Completed |
| Read | ✅ Completed |
| Update | ✅ Completed |
| Delete | ✅ Completed |

The EC2 instance was also verified to have access to AWS services through the attached IAM role.

---

## Evidence

Screenshots for the lab submission include:

- EC2 instance and application
- DynamoDB table
- IAM role attached to EC2
- Create operation
- Read operation
- Update operation
- Delete operation
- DynamoDB item verification

---

## Repository

GitHub Repository: [https://github.com/Lebronmeow/cloud-lab-5-assignment-1](https://github.com/Lebronmeow/cloud-lab-5-assignment-1)

---

## Conclusion

Lab 5 Assignment 1 was successfully implemented using Amazon EC2, Amazon DynamoDB, and AWS IAM. The Flask application was deployed on EC2 and connected to the `gitea-lab5-crud` DynamoDB table. All four required CRUD operations — Create, Read, Update, and Delete — were demonstrated successfully.

The EC2 instance accesses DynamoDB through the `gitea-lab5-dynamodb-role` IAM role without using hardcoded AWS credentials.
