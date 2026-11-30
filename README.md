# FitTrack – Fitness Tracker Application

**FitTrack** is a Python-based fitness tracking application developed for CS 361. The program provides users with tools to manage personal fitness goals, calculate Body Mass Index (BMI), and access motivational messages.

The application incorporates a separate calculation microservice using ZeroMQ to perform mathematical operations required for BMI calculations.

### Features

#### 1. Fitness Goal Management

- Add personal fitness goals.
- View a list of saved goals.
- Remove existing goals.
- Learn about the SMART goal framework (Specific, Measurable, Achievable, Relevant, and Time-bound).

#### 2. BMI Calculator

- Accepts user height (inches) and weight (pounds).
- Uses a separate calculation microservice to perform multiplication and division operations.
- Calculates BMI using a calculation microservice

- Displays the calculated BMI and corresponding weight classification.

#### 3. Motivational Messages

- Displays randomly selected motivational messages.
- Allows users to generate a new message.
- Provides encouragement to support consistency and goal-setting.

### Technologies Used

- **Python** – Application logic and interactive command-line interface.
- **ZeroMQ (PyZMQ)** – Communication between the application and calculation microservice.
- **JSON** – Structured request and response messages.
- **Python Random Module** – Random selection of motivational messages.

