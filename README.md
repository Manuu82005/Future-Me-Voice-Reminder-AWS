# 🚀 Future Me Voice Reminder using AWS Serverless Architecture

## 📌 Project Overview

Future Me Voice Reminder is a serverless AWS-based application that creates a personal future reminder message and delivers it at a scheduled time.

The application converts a text message into a voice MP3 file using Amazon Polly, stores the audio file in Amazon S3, and uses Amazon EventBridge Scheduler to trigger future reminders. Notification is sent using Amazon SNS.

This project demonstrates an event-driven serverless architecture using AWS managed services.

---
# 🏗️ Architecture
User
|
↓
API Gateway
|
↓
AWS Lambda
|
↓
Amazon Polly
|
↓
Amazon S3
|
↓
Amazon EventBridge Scheduler
|
↓
Notification Lambda
|
↓
Amazon SNS
|
↓
Email Notification

---

# ☁️ AWS Services Used

## 🔹 Amazon API Gateway

- Provides API endpoint to receive user requests.
- Acts as the entry point of the application.

---

## 🔹 AWS Lambda

Two Lambda functions are used:

### 1. FutureMeVoiceGenerator

Responsibilities:

- Generates future reminder message.
- Converts text into speech using Amazon Polly.
- Stores generated MP3 file in Amazon S3.

---

### 2. SendReminderNotification

Responsibilities:

- Triggered by Amazon EventBridge Scheduler.
- Sends reminder notification using Amazon SNS.

---

## 🔹 Amazon Polly

- Text-to-Speech service.
- Converts reminder message into natural voice.
- Generates MP3 audio output.

---

## 🔹 Amazon S3

- Stores generated voice reminder files.
- Provides scalable and secure object storage.

Example:
future-message.mp3

---

## 🔹 Amazon EventBridge Scheduler

- Schedules reminders for future dates.
- Automatically triggers Lambda functions.

Example:
Reminder Schedule:
20 September 2026
10:00 AM

---

## 🔹 Amazon SNS

- Sends reminder notifications.
- Delivers email messages to subscribed users.

---

## 🔹 Amazon CloudWatch

- Monitors Lambda execution.
- Stores logs for debugging and monitoring.

---

# ⚙️ Project Workflow

1. User sends reminder message using API Gateway.

2. API Gateway invokes FutureMeVoiceGenerator Lambda.

3. Lambda sends text message to Amazon Polly.

4. Polly converts text into speech and generates MP3.

5. MP3 file is stored in Amazon S3 bucket.

6. EventBridge Scheduler waits for the configured future date.

7. EventBridge triggers SendReminderNotification Lambda.

8. SNS sends reminder email notification.

---

# ✨ Features

✅ Serverless AWS Architecture  
✅ Text-to-Speech Conversion  
✅ Future Date Scheduling  
✅ MP3 Audio Generation  
✅ Cloud Storage using S3  
✅ Event Driven Workflow  
✅ Email Notification System  

---

# 📂 Project Structure
Future-Me-Voice-Reminder-AWS

│
├── lambda
│ │
│ ├── FutureMeVoiceGenerator
│ │ └── lambda_function.py
│ │
│ └── SendReminderNotification
│ └── lambda_function.py
│
├── architecture
│ └── architecture-diagram.png
│
├── screenshots
│ ├── lambda-success.png
│ ├── s3-output.png
│ ├── eventbridge.png
│ ├── sns-email.png
│ └── cloudwatch.png
│
├── docs
│ └── project-flow.md
│
└── README.md

---

# 📸 Project Screenshots

## Architecture Diagram

![Architecture Diagram](architecture/architecture-diagram.png)


## Lambda Voice Generator Success

![Lambda Success](screenshots/lambda-success.png)


## S3 MP3 Output

![S3 Output](screenshots/s3-output.png)


## EventBridge Scheduler

![EventBridge](screenshots/eventbridge.png)


## SNS Email Notification

![SNS Email](screenshots/sns-email.png)


## CloudWatch Logs

![CloudWatch Logs](screenshots/cloudwatch.png)


---

# 🎯 Learning Outcomes

Through this project I learned:

- AWS Lambda serverless computing
- API Gateway integration
- Amazon Polly Text-to-Speech
- Amazon S3 object storage
- EventBridge scheduling
- SNS notification service
- CloudWatch monitoring
- Event-driven architecture

---

# 🚀 Future Improvements

- Add user authentication using Amazon Cognito
- Store reminder details using DynamoDB
- Create web dashboard
- Add AI generated personalized messages
- Add mobile notification support