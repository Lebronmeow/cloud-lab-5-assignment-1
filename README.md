# Cloud Computing Lab 5 – Assignment 1
## Deploy and Connect Database for the Lab 4 Application

This assignment deploys the same database type used by the Lab 4 application on AWS and connects the existing Lab 4 application to the cloud database.

The Lab 4 application is **Gitea**, and the database used is **PostgreSQL**. Therefore, Assignment 1 uses **Amazon RDS for PostgreSQL** and connects the existing Gitea application running on Amazon EC2 to the RDS database.

---

## Architecture

```text
                    Internet
                       |
                       |
                Public IP Address
                 13.200.229.47
                       |
                       |
                    Nginx
                     :80
                       |
                       |
                    Gitea
                    :3000
                       |
                       |
              PostgreSQL on Amazon RDS
                       |
        gitea-lab5-db...rds.amazonaws.com
```

---

## AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon EC2 | Hosts the Gitea application |
| Amazon RDS | Hosts the PostgreSQL database |
| Amazon VPC | Provides networking between EC2 and RDS |
| Security Groups | Controls network access to EC2 and RDS |

---

## EC2 Instance

The existing Lab 4 Gitea application was deployed on an Ubuntu EC2 instance.

**Application URL:**

```
http://13.200.229.47
```

Nginx listens on port 80 and forwards requests to the Gitea application running locally on port 3000.

The Gitea service was verified using:

```bash
sudo systemctl status gitea
```

Gitea was also verified locally using:

```bash
curl -I http://127.0.0.1:3000
```

Expected response:

```
HTTP/1.1 200 OK
```

---

## Amazon RDS PostgreSQL

### RDS Instance

| Field | Value |
|---|---|
| DB Instance Identifier | `gitea-lab5-db` |
| Database Engine | PostgreSQL |
| Database Name | `gitea` |
| Database User | `gitea` |
| Port | `5432` |
| AWS Region | `ap-south-1` |

### RDS Endpoint

```
gitea-lab5-db.cl06y80ycbgr.ap-south-1.rds.amazonaws.com
```

### Gitea Database Configuration

Gitea was configured to use the RDS PostgreSQL database instead of a local database.

The relevant configuration in `/etc/gitea/app.ini` is:

```ini
[database]
DB_TYPE = postgres
HOST = gitea-lab5-db.cl06y80ycbgr.ap-south-1.rds.amazonaws.com:5432
NAME = gitea
USER = gitea
PASSWD = [REDACTED]
SSL_MODE = require
```

> The database password is intentionally not included in this README.

### Database Connectivity Verification

The PostgreSQL connection was verified from the EC2 instance using:

```bash
PGPASSWORD='RDS_PASSWORD' psql \
  -h gitea-lab5-db.cl06y80ycbgr.ap-south-1.rds.amazonaws.com \
  -p 5432 \
  -U gitea \
  -d gitea \
  -c "SELECT current_user, current_database();"
```

Successful output confirmed:

```
current_user | current_database
-------------+----------------
gitea        | gitea
```

### Gitea Database Verification

Gitea's built-in database health check was used to verify the RDS connection:

```bash
sudo -u git /usr/local/bin/gitea doctor check \
  --config /etc/gitea/app.ini
```

The final successful verification showed:

```
[1] Check paths and basic configuration
OK

[2] Check Database Version
OK

[3] Check if user with wrong type exist
OK

[4] Check if OpenSSH authorized_keys file is up-to-date
OK

[5] Synchronize repo HEADs
OK
```

This confirmed that Gitea was successfully connected to the RDS PostgreSQL database.

---

## CRUD Demonstration

The Lab 5 requirement specifies that the Lab 4 application must demonstrate all CRUD operations using the deployed database.

The Gitea application was used to perform application-level database operations.

- **Create** — A user and repository were created through the Gitea web application.
- **Read** — The created user and repository were viewed through the Gitea interface.
- **Update** — Repository/user information was modified through the Gitea application.
- **Delete** — The relevant application data was deleted through the Gitea interface where applicable.

These operations demonstrate application interaction with the PostgreSQL database hosted on Amazon RDS.

---

## Security Configuration

The RDS database is accessed from the EC2 instance over PostgreSQL port `5432`.

The intended security architecture is:

```text
EC2 Security Group
        |
        | TCP 5432
        ↓
RDS Security Group
```

RDS database access should be restricted to the EC2 Security Group rather than allowing PostgreSQL access from `0.0.0.0/0`.

SSH access to the EC2 instance is also restricted according to the configured Security Group rules.

---

## Nginx Configuration

Nginx is used as the public-facing web server.

```text
Client
  |
  | HTTP :80
  ↓
Nginx
  |
  | proxy
  ↓
Gitea :3000
```

The Gitea service listens locally on `127.0.0.1:3000`.

Nginx exposes the application publicly through `http://13.200.229.47`.

---

## Technologies Used

- Amazon EC2
- Amazon RDS
- PostgreSQL
- Gitea
- Nginx
- Ubuntu
- AWS VPC
- AWS Security Groups
- Git
- GitHub

---

## Verification Commands

**Check Gitea Service**
```bash
sudo systemctl status gitea
```

**Check Gitea Port**
```bash
sudo ss -ltnp | grep ':3000'
```

**Check Nginx**
```bash
sudo systemctl status nginx
```

**Test Gitea Locally**
```bash
curl -I http://127.0.0.1:3000
```

**Test Public Application**
```bash
curl -I http://13.200.229.47
```

Expected:
```
HTTP/1.1 200 OK
```

**Check RDS Connection**
```bash
PGPASSWORD='RDS_PASSWORD' psql \
  -h gitea-lab5-db.cl06y80ycbgr.ap-south-1.rds.amazonaws.com \
  -p 5432 \
  -U gitea \
  -d gitea \
  -c "SELECT current_user, current_database();"
```

**Check Gitea Database Health**
```bash
sudo -u git /usr/local/bin/gitea doctor check \
  --config /etc/gitea/app.ini
```

---

## Evidence / Screenshots

The following evidence can be included in the lab submission:

- EC2 instance running
- EC2 Security Group configuration
- RDS PostgreSQL instance
- RDS endpoint and connectivity settings
- Gitea running on the EC2 instance
- Gitea application accessible through the public EC2 IP
- Gitea database configuration with the password redacted
- Successful PostgreSQL connection from EC2
- Successful `gitea doctor check`
- CRUD operations performed through the Gitea application

---

## GitHub Repository

```
https://github.com/Lebronmeow/cloud-lab-5-assignment-1
```

---

## Conclusion

Assignment 1 successfully deploys the same database type used by the Lab 4 application.

The existing Gitea application running on Amazon EC2 was connected to a PostgreSQL database hosted on Amazon RDS. Database connectivity was verified from the EC2 instance and through Gitea's database health checks.

The final architecture is:

```text
Internet
   |
   ↓
EC2
   |
   ├── Nginx :80
   |      |
   |      ↓
   |    Gitea :3000
   |      |
   |      ↓
   |   RDS PostgreSQL :5432
   |
   └── Security Groups
```

The application and database were successfully deployed and verified on AWS.
