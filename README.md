# Workout Plan Generator

An AI-powered workout plan generator built with Python, Streamlit, and Groq. The application generates personalized workout plans based on an individual's fitness goals, experience level, workout frequency, available equipment, and reported injuries or physical limitations.

## Features

- **Personalized workout plans:** Generate plans based on fitness goals such as building muscle, losing fat, improving endurance, and general fitness.
- **Experience-based recommendations:** Tailor exercises to beginner, intermediate, and advanced fitness levels.
- **Flexible workout schedules:** Choose between 1 and 7 workout days per week.
- **Equipment-aware exercises:** Generate exercises based on the equipment available to the user.
- **Injury and limitation awareness:** Consider reported injuries and physical limitations when generating recommendations.
- **Structured workout output:** Include workout overview, daily workout focus, warm-up, exercises, sets, repetitions, rest periods, cool-down, and progression guidance.
- **Error handling:** Handle missing API keys, authentication failures, API rate limits, connection errors, and unexpected API responses.

## Technology Stack

- **Python** – Application logic and integration.
- **Streamlit** – Web-based user interface.
- **Groq API** – Large language model inference.
- **python-dotenv** – Environment variable management.

## Project Structure

```text
workout-plan-generator/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Prerequisites

- Python 3.10 or later
- A Groq API key
- Internet connectivity

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd workout-plan-generator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the Groq API key

Create a `.env` file in the project root directory:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace `your_groq_api_key` with your actual Groq API key.

You can obtain an API key from [Groq Console](https://console.groq.com/).

### 4. Run the application

```bash
streamlit run app.py
```

The application will be available at:

`http://localhost:8501`

## How to Use

1. Select your fitness goal.
2. Choose your experience level.
3. Select the number of workout days per week.
4. Select the equipment available to you.
5. Optionally provide details about injuries or physical limitations.
6. Click **Generate Plan**.
7. Review the generated workout plan.

## Validation/Test

The following scenarios can be used to validate the application's input handling, prompt behavior, and error handling.

### Home Screen

![Home Screen](tests/home.png)

### 1. Valid Input – General Fitness

- Fitness Goal: General fitness
- Experience Level: Beginner
- Workout Days: 3
- Equipment: No equipment
- Injuries: None

**Expected result:** A structured three-day workout plan containing bodyweight exercises, warm-ups, cool-downs, and progression guidance.

**Figure 1**
![Successfull Scenario-1](tests/successful-generation-1.png)
**Figure 2**
![Successfull Scenario-2](tests/successful-generation-2.png)
**Figure 3**
![Successfull Scenario-3](tests/successful-generation-3.png)
**Figure 4**
![Successfull Scenario-4](tests/successful-generation-4.png)
**Figure 5**
![Successfull Scenario-5](tests/successful-generation-5.png)

### 2. Equipment Constraint Validation

- Fitness Goal: Build muscle
- Experience Level: Intermediate
- Workout Days: 4
- Equipment: Home dumbbells
- Injuries: None

**Expected result:** The generated plan should use only the selected dumbbells and bodyweight exercises. It should not recommend barbells or gym machines.

**Figure 1**
![Equipment Constraint Validation-1](tests/equipment-restriction-1.png)
**Figure 2**
![Equipment Constraint Validation-2](tests/equipment-restriction-2.png)
**Figure 3**
![Equipment Constraint Validation-3](tests/equipment-restriction-3.png)
**Figure 4**
![Equipment Constraint Validation-4](tests/equipment-restriction-4.png)
**Figure 5**
![Equipment Constraint Validation-5](tests/equipment-restriction-5.png)
**Figure 6**
![Equipment Constraint Validation-6](tests/equipment-restriction-6.png)

### 3. Injury and Physical Limitation Validation

- Fitness Goal: General fitness
- Experience Level: Beginner
- Workout Days: 1
- Equipment: Home dumbbells
- Injuries: Avoid overhead pressing due to shoulder discomfort.

**Expected result:** The generated plan should respect the stated movement restriction, avoid overhead pressing and its variations, and include an appropriate healthcare professional disclaimer.

**Figure 1**
![Injury Restriction-1](tests/injury-restriction-1.png)
**Figure 2**
![Injury Restriction-2](tests/injury-restriction-2.png)
**Figure 3**
![Injury Restriction-3](tests/injury-restriction-3.png)
**Figure 4**
![Injury Restriction-4](tests/injury-restriction-4.png)

### 4. Workout Frequency Validation

- Fitness Goal: Lose fat
- Experience Level: Beginner
- Workout Days: 1
- Equipment: No equipment
- Injuries: None

**Expected result:** The application should generate a plan for exactly one workout day, without adding extra workout days.

**Figure 1**
![Workout Frequency Validation-1](tests/workout-frequency-validation-1.png)
**Figure 2**
![Workout Frequency Validation-2](tests/workout-frequency-validation-2.png)
**Figure 3**
![Workout Frequency Validation-3](tests/workout-frequency-validation-3.png)
**Figure 4**
![Workout Frequency Validation-4](tests/workout-frequency-validation-4.png)

### 5. Missing Equipment Validation

- Leave the equipment selection empty.
- Click **Generate Plan**.

**Expected result:** The application should display a validation warning asking the user to select available equipment. No API request should be made.

**Figure 1**
![Missing Equipment Validation-1](tests/missing-equipment.png)

### 6. Conflicting Equipment Selection

- Select both `No equipment` and another equipment option.
- Click **Generate Plan**.

**Expected result:** The application should display a warning about conflicting equipment availability.

**Figure 1**
![Conflicting Equipment Validation-1](tests/conflicting-equipment.png)

### 7. Missing API Key Validation

- Remove or temporarily rename the `GROQ_API_KEY` entry in the `.env` file.
- Restart the application and submit a valid workout request.

**Expected result:** The application should display a friendly message indicating that the Groq API key is missing.

**Figure 1**
![Missing API Key-1](tests/Missing_Groq_Key.png)

### 8. API Error Handling

- Test with an invalid API key to simulate an authentication failure.
- Where practical, simulate API rate-limit and connection failures.

**Expected result:** The application should display an appropriate user-friendly error message rather than exposing an unhandled exception.

**Figure 1**
![API Error-1](tests/invalid_groq_api_key.png)

## Disclaimer

This application generates AI-assisted workout suggestions for informational and educational purposes only. It does not provide medical advice, diagnosis, or treatment. Users with injuries, medical conditions, or physical limitations should consult an appropriate healthcare professional before starting or modifying an exercise program.
