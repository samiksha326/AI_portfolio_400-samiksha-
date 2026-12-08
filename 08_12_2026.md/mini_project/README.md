# AI-Powered Call Centre Transcript Quality Scorer

## 1. Project Overview

The Call Centre Transcript Quality Scorer is an AI-powered web application that analyses customer service call transcripts, evaluates agent performance, and provides coaching suggestions.

The application uses Python, Streamlit, Pandas, and Groq AI.

## 2. Project Objectives

- Analyse call centre transcripts.
- Evaluate customer service quality.
- Calculate agent performance statistics.
- Generate AI-powered call summaries.
- Identify areas for agent improvement.
- Provide personalised coaching suggestions.

## 3. Technologies Used

- Python
- Streamlit
- Pandas
- Groq API
- Visual Studio Code

## 4. Main Features

### CSV Upload
Upload call transcript datasets in CSV format and preview the records.

### Data Validation
Check required columns, missing data, and empty CSV files.

### Agent Performance Dashboard
Display total calls, average call duration, and resolution rates.

### Performance Charts
Visualise agent resolution rates and average call durations.

### AI Call Evaluation
Generate:
- Three-point call summaries.
- Five quality checklist scores.
- Transcript evidence for positive scores.
- AI-generated coaching suggestions.

### Evidence Verification
Verify that the evidence quoted by AI exists in the original transcript.

## 5. Project Structure

```text
mini_project/
│
├── app.py
├── generate_data.py
├── requirements.txt
├── README.md
├── test-log.md
├── .env.example
├── .gitignore
│
├── data/
│   └── call_transcripts.csv
│
├── prompts/
│   └── prompts.md
│
└── .streamlit/
    └── secrets.toml
```

Note: `secrets.toml` contains the private API key and must not be uploaded to GitHub.

## 6. Installation and Setup

### Step 1: Install Python

Install Python on your computer.

### Step 2: Install Required Libraries

Open the VS Code terminal and run:

```bash
pip install -r requirements.txt
```

### Step 3: Configure Groq API Key

Create the following file:

`.streamlit/secrets.toml`

Add your Groq API key:

```toml
GROQ_API_KEY = "your_groq_api_key"
```

Never share your actual API key publicly.

### Step 4: Run the Application

Open the terminal in the project folder and execute:

```bash
py -m streamlit run app.py
```

The application will open in your web browser.

## 7. Testing

The application was tested using:

- Valid CSV dataset.
- Invalid CSV file.
- Empty CSV file.
- Multiple call transcripts.
- Short call transcripts.
- AI summary generation.
- Quality checklist evaluation.
- Evidence verification.
- Agent performance charts.

## 8. Expected Outcome

The application provides an interactive dashboard that helps evaluate call centre agent performance, analyse customer conversations, identify service quality gaps, and generate improvement suggestions.

## 9. Conclusion

The project demonstrates how Artificial Intelligence and data analysis can support call centre quality monitoring. It helps organise transcript evaluation, measure agent performance, and provide useful coaching recommendations.

**Project Title:** AI-Powered Call Centre Transcript Quality Scorer