# 📘 Future Me Voice Reminder - Project Documentation

## Project Description

Future Me Voice Reminder is a serverless AWS application that creates a future reminder message and converts it into an audio format.

The system uses AWS Lambda, Amazon Polly, Amazon S3, Amazon EventBridge Scheduler, and Amazon SNS to automate future reminders.

---

# 🔄 Project Flow

## 1. API Gateway

API Gateway acts as an entry point for user requests.

User sends a reminder message through API Gateway.

↓

## 2. Lambda - FutureMeVoiceGenerator

Lambda processes the request and generates the reminder message.

Responsibilities:

- Receive message
- Convert text into speech
- Store audio output

↓

## 3. Amazon Polly

Amazon Polly converts the text message into natural speech.

Output:
future-message.mp3

↓

## 4. Amazon S3

Generated MP3 file is stored in an S3 bucket.

S3 provides scalable cloud storage.

↓

## 5. EventBridge Scheduler

EventBridge schedules the reminder for a future date and time.

Example:

↓

## 4. Amazon S3

Generated MP3 file is stored in an S3 bucket.

S3 provides scalable cloud storage.

↓

## 5. EventBridge Scheduler

EventBridge schedules the reminder for a future date and time.

Example:

↓

## 4. Amazon S3

Generated MP3 file is stored in an S3 bucket.

S3 provides scalable cloud storage.

↓

## 5. EventBridge Scheduler

EventBridge schedules the reminder for a future date and time.

Example:
20 September 2026
10:00 AM

↓

## 6. Notification Lambda

EventBridge triggers SendReminderNotification Lambda.

This Lambda sends notification using SNS.

↓

## 7. Amazon SNS

SNS delivers the reminder notification through email.

---

# 🏗️ AWS Architecture
API Gateway
|
↓
Lambda
|
↓
Amazon Polly
|
↓
Amazon S3
|
↓
EventBridge Scheduler
|
↓
Notification Lambda
|
↓
SNS Email

---

# 🔐 Security

- IAM roles are used for AWS service permissions.
- AWS managed policies control access between services.
- No credentials are stored inside code.

---

# 📊 Monitoring

Amazon CloudWatch is used for:

- Lambda execution logs
- Error tracking
- Performance monitoring

---

# 🎯 Outcome

Successfully created an event-driven serverless reminder system using AWS services.
