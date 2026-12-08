
# Import Streamlit to create the website
import streamlit as st

# Import Pandas to read and analyse CSV data
import pandas as pd

# Import Groq to connect our website with AI
from groq import Groq

# Import JSON to read the structured response returned by AI
import json

# --------------------------------------------------
# AI FUNCTION: ANALYSE A CUSTOMER CALL
# --------------------------------------------------

def analyse_call(transcript):

    # Read the Groq API key from the secure secrets file
    api_key = st.secrets["GROQ_API_KEY"]

    # Create a connection to Groq AI
    client = Groq(api_key=api_key)

    # Give instructions to AI about how to evaluate the call
    prompt = f"""
    You are an expert call centre quality evaluator.

    Analyse the following customer service call transcript.

    TRANSCRIPT:
    {transcript}

    TASK 1: CALL SUMMARY
    Write exactly 3 short bullet points:
    1. Customer issue
    2. Agent action
    3. Call outcome

    TASK 2: QUALITY CHECKLIST

    Evaluate these five criteria:
    1. Greeting
    2. Verification
    3. Empathy
    4. Resolution
    5. Closing

    For each criterion:
    - Give a score of Yes or No.
    - Provide an exact supporting quote from the transcript.
    - If there is no clear supporting quote, give No.
    - Never invent or change a transcript quote.

    TASK 3: COACHING TIP

    Give one short, practical suggestion to help the agent improve.

    Return ONLY valid JSON using this exact structure:

    {{
        "summary": [
            "Customer issue",
            "Agent action",
            "Call outcome"
        ],
        "checklist": {{
            "greeting": {{
                "score": "Yes",
                "evidence": "Exact transcript quote"
            }},
            "verification": {{
                "score": "Yes",
                "evidence": "Exact transcript quote"
            }},
            "empathy": {{
                "score": "Yes",
                "evidence": "Exact transcript quote"
            }},
            "resolution": {{
                "score": "Yes",
                "evidence": "Exact transcript quote"
            }},
            "closing": {{
                "score": "Yes",
                "evidence": "Exact transcript quote"
            }}
        }},
        "coaching_tip": "One practical suggestion"
    }}
    """

    # Send the transcript and evaluation instructions to Groq AI
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    # Get the AI-generated response
    ai_response = response.choices[0].message.content

    # Convert the JSON response into a Python dictionary
    result = json.loads(ai_response)

    # Return the complete call analysis
    return result

# --------------------------------------------------
# FUNCTION: VERIFY AI EVIDENCE
# --------------------------------------------------

def verify_evidence(result, transcript):

    # Get the quality checklist from the AI result
    checklist = result.get("checklist", {})

    # Check all five quality criteria
    criteria = [
        "greeting",
        "verification",
        "empathy",
        "resolution",
        "closing"
    ]

    # Check each criterion one by one
    for criterion in criteria:

        # Get the score and evidence for this criterion
        item = checklist.get(criterion, {})

        # Read the score given by AI
        score = str(item.get("score", "No")).strip().lower()

        # Read the supporting quote given by AI
        evidence = str(item.get("evidence", "")).strip()

        # Allow Yes only if the exact quote exists in the transcript
        if score == "yes" and evidence and evidence in transcript:

            item["score"] = "Yes"

        else:
            # Change the score to No if evidence is missing or incorrect
            item["score"] = "No"

            # Remove unsupported evidence
            item["evidence"] = ""

        # Save the verified result
        checklist[criterion] = item

    # Update the checklist in the AI result
    result["checklist"] = checklist

    # Return the verified result
    return result


# --------------------------------------------------
# STEP 1: CONFIGURE THE WEBSITE
# --------------------------------------------------

st.set_page_config(
    page_title="Call Centre Quality Scorer",
    page_icon="📞",
    layout="wide"
)

# STEP 1.1: APPLY CUSTOM WEBSITE DESIGN
# This CSS improves the appearance of the Streamlit dashboard.


# STEP 1.1: CUSTOM WEBSITE DESIGN
# A professional dark sage-green theme with white text.

st.markdown("""
<style>

/* 1. Main website background */
html, body,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #526B5B !important;
}

/* 2. Main text colour */
.stApp p,
.stApp label,
.stApp li,
.stApp span {
    color: #FFFFFF !important;
}

/* 3. All main headings */
h1, h2, h3, h4, h5, h6 {
    color: #FFFFFF !important;
    font-weight: 700;
}

/* 4. Metric cards */
[data-testid="stMetric"] {
    background-color: #718879;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #A5B5A8;
}

/* 5. Metric numbers */
[data-testid="stMetricValue"],
[data-testid="stMetricLabel"] {
    color: #FFFFFF !important;
}

/* 6. Buttons */
.stButton > button {
    background-color: #354D3E;
    color: #FFFFFF !important;
    border-radius: 8px;
    border: 1px solid #FFFFFF;
    padding: 10px 20px;
}

/* 7. Button hover effect */
.stButton > button:hover {
    background-color: #263C2F;
    color: #FFFFFF !important;
    border: 1px solid #FFFFFF;
}

/* 8. Input fields */
.stTextInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #263C2F !important;
    border-radius: 8px;
}

/* 9. Dropdown fields */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #263C2F !important;
}

/* 10. Data tables */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* 11. Horizontal divider */
hr {
    border-color: #A5B5A8;
}

/* 12. File uploader */
[data-testid="stFileUploader"] {
    background-color: #718879;
    border-radius: 10px;
    padding: 12px;
}


/* 13. Chart containers */
[data-testid="stVegaLiteChart"],
[data-testid="stArrowVegaLiteChart"] {
    background-color: #FFFFFF;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #DDD4C6;
}

/* 14. Table container */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    padding: 10px;
    border-radius: 12px;
    border: 1px solid #DDD4C6;
}

/* 15. Table text */
[data-testid="stDataFrame"] * {
    color: #263C2F;
}

/* 16. Section spacing */
[data-testid="stVerticalBlock"] {
    gap: 1rem;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# STEP 2: DISPLAY WEBSITE TITLE
# --------------------------------------------------

st.title("📞 Call Centre Transcript Quality Scorer")

st.write(
    "Analyse customer service calls, evaluate agent performance, "
    "and generate AI-powered coaching suggestions."
)


# --------------------------------------------------
# STEP 3: DISPLAY WELCOME MESSAGE
# --------------------------------------------------

st.info(
    "Upload your call centre CSV file to begin analysing "
    "agent performance."
)


# --------------------------------------------------
# STEP 4: DISPLAY PROJECT FEATURES
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("📂 CSV Upload")
    st.write("Upload call transcript data.")

with col2:
    st.subheader("📊 Performance Analysis")
    st.write("Analyse agent performance.")

with col3:
    st.subheader("🤖 AI Evaluation")
    st.write("Generate AI coaching suggestions.")


# --------------------------------------------------
# STEP 5: CREATE CSV UPLOAD SECTION
# --------------------------------------------------

st.divider()

st.header("📂 Upload Call Transcript Dataset")

# Allow users to upload a CSV file
uploaded_file = st.file_uploader(
    "Choose your call transcripts CSV file",
    type=["csv"]
)


# --------------------------------------------------
# STEP 6: DEFINE REQUIRED CSV COLUMNS
# --------------------------------------------------

# These columns must be available in the uploaded CSV
required_columns = [
    "call_id",
    "agent_id",
    "call_date",
    "duration_sec",
    "transcript",
    "resolved"
]


# --------------------------------------------------
# STEP 7: READ AND VALIDATE THE CSV FILE
# --------------------------------------------------

if uploaded_file is not None:

    try:
        # Read the uploaded CSV file
        df = pd.read_csv(uploaded_file)

        # Check whether the file contains records
        if df.empty:
            st.error("The uploaded CSV file is empty.")

        else:
            # Find any missing required columns
            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            # Stop analysis if required columns are missing
            if missing_columns:
                st.error(
                    f"Missing required columns: {missing_columns}"
                )

            else:
                # Display upload success message
                st.success("CSV file uploaded successfully!")

                # Display the total number of calls
                st.metric(
                    "Total Call Records",
                    len(df)
                )

                # Show the first 10 rows of the dataset
                st.subheader("📋 Dataset Preview")

                st.dataframe(
                    df.head(10),
                    use_container_width=True
                )


                # --------------------------------------------------
                # STEP 8: PREPARE DATA FOR ANALYSIS
                # --------------------------------------------------

                # Convert call duration into numeric values
                df["duration_sec"] = pd.to_numeric(
                    df["duration_sec"],
                    errors="coerce"
                )

                # Remove records with missing agent IDs
                df = df.dropna(subset=["agent_id"])

                # Convert resolution values into Yes or No format
                df["resolved"] = (
                    df["resolved"]
                    .astype(str)
                    .str.strip()
                    .str.lower()
                )


                # --------------------------------------------------
                # STEP 9: CALCULATE AGENT PERFORMANCE
                # --------------------------------------------------

                # Group all calls according to agent ID
                agent_analysis = df.groupby("agent_id").agg(

                    # Count the number of calls handled by each agent
                    total_calls=("call_id", "count"),

                    # Calculate the average call duration
                    avg_duration=("duration_sec", "mean"),

                    # Count the calls marked as resolved
                    resolved_calls=(
                        "resolved",
                        lambda values: (values == "yes").sum()
                    )
                ).reset_index()


                # --------------------------------------------------
                # STEP 10: CALCULATE RESOLUTION RATE
                # --------------------------------------------------

                # Calculate the percentage of resolved calls
                agent_analysis["resolution_rate"] = (
                    agent_analysis["resolved_calls"]
                    / agent_analysis["total_calls"]
                ) * 100

  
                # Round average duration to 2 decimal places
                agent_analysis["avg_duration"] = (
                    agent_analysis["avg_duration"].round(2)
                )

                # Round resolution rate to 2 decimal places
                agent_analysis["resolution_rate"] = (
                    agent_analysis["resolution_rate"].round(2)
                )


                # --------------------------------------------------
                # STEP 11: DISPLAY AGENT PERFORMANCE
                # --------------------------------------------------

                st.divider()

                st.header("📊 Agent Performance Analysis")

                # Create three columns for agent performance metrics
                card1, card2, card3 = st.columns(3)

                # Display the total number of agents
                card1.metric(
                    "Total Agents",
                    len(agent_analysis)
                )

                # Display the highest resolution percentage
                card2.metric(
                    "Best Resolution Rate",
                    f"{agent_analysis['resolution_rate'].max():.2f}%"
                )

                # Display the average call duration across agents
                card3.metric(
                    "Average Call Duration",
                    f"{agent_analysis['avg_duration'].mean():.2f} sec"
                )


                # Display the performance table
                st.dataframe(
                    agent_analysis,
                    use_container_width=True
                )


                # Display the agent resolution performance chart
                st.subheader("📊 Agent Resolution Performance")

                # Compare the resolution percentage of each agent
                st.bar_chart(
                    agent_analysis,
                    x="agent_id",
                    y="resolution_rate"
                )

                # Display a heading for average call duration
                st.subheader("⏱️ Average Call Duration by Agent")

                # Compare the average call duration of each agent
                st.bar_chart(
                    agent_analysis,
                    x="agent_id",
                    y="avg_duration"
                )



                # --------------------------------------------------
                # STEP 12: DISPLAY OVERALL PERFORMANCE
                # --------------------------------------------------

                st.subheader("📈 Overall Call Centre Statistics")

                # Calculate the average duration of all valid calls
                overall_avg_duration = df["duration_sec"].mean()

                # Calculate the overall resolution percentage
                overall_resolution_rate = (
                    (df["resolved"] == "yes").sum() / len(df)
                ) * 100

                # Create three columns for performance metrics
                metric1, metric2, metric3 = st.columns(3)

                # Display total calls
                metric1.metric(
                    "Total Calls",
                    len(df)
                )

                # Display average duration in seconds
                metric2.metric(
                    "Average Duration",
                    f"{overall_avg_duration:.2f} sec"
                    if pd.notna(overall_avg_duration)
                    else "N/A"
                )

                # Display overall resolution rate
                metric3.metric(
                    "Resolution Rate",
                    f"{overall_resolution_rate:.2f}%"
                )


    except Exception as error:
        # Display an error if something goes wrong
        st.error(f"An error occurred: {error}")

# --------------------------------------------------
# STEP 13: TEST THE GROQ AI CONNECTION
# --------------------------------------------------

# Display a heading for the AI connection test
st.divider()
st.header("🤖 Groq AI Connection")

# Create a button to test the AI connection
if st.button("Test Groq Connection"):

    try:
        # Read the API key from the secure secrets file
        api_key = st.secrets["GROQ_API_KEY"]

        # Create a connection to the Groq AI service
        client = Groq(api_key=api_key)

        # Send a simple message to test the AI
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "user",
                    "content": "Reply with: Groq connection successful!"
                }
            ]
        )

        # Display the AI response
        st.success("Groq API connected successfully!")

        st.write(response.choices[0].message.content)

    except Exception as error:
        # Display an error if the connection fails
        st.error(f"Groq connection failed: {error}")

# --------------------------------------------------
# STEP 14: DISPLAY AI CALL ANALYSIS
# --------------------------------------------------

# Display a divider and section heading
st.divider()
st.header("🤖 AI Call Quality Evaluation")

# Check whether a CSV file has been uploaded successfully
if uploaded_file is not None and "df" in locals() and not df.empty:

    # Create a dropdown containing all available call IDs
    selected_call = st.selectbox(
        "Select a call to analyse",
        df["call_id"].astype(str).tolist()
    )

    # Create a button to start AI analysis
    if st.button("Analyse Selected Call"):

        try:
            # Find the selected call in the dataset
            call_data = df[
                df["call_id"].astype(str) == selected_call
            ].iloc[0]

            # Get the transcript of the selected call
            transcript = str(call_data["transcript"])

            # Check whether the transcript is empty
            if not transcript.strip():

                st.warning("This call has no transcript to analyse.")

            else:

                # Show a loading message while AI analyses the call
                with st.spinner("AI is analysing the call..."):

                    # Send the transcript to the AI analysis function
                    result = analyse_call(transcript)

                    # Verify every AI-generated evidence quote
                    result = verify_evidence(result, transcript)

                # Display a success message
                st.success("Call analysis completed!")

                # Save the result for later display
                st.session_state["call_analysis"] = result

                # Save the selected call ID
                st.session_state["selected_call"] = selected_call

        except Exception as error:

            # Display an error if analysis fails
            st.error(f"Call analysis failed: {error}")

else:

    # Ask the user to upload a valid CSV file first
    st.info("Please upload a valid call transcript CSV file first.")


# --------------------------------------------------
# STEP 15: DISPLAY AI ANALYSIS RESULTS
# --------------------------------------------------

# Check whether an AI analysis result is available
if "call_analysis" in st.session_state:

    # Get the saved AI analysis result
    result = st.session_state["call_analysis"]

    # Display the selected call ID
    st.divider()
    st.subheader(
        f"📞 Analysis Results: {st.session_state['selected_call']}"
    )

    # --------------------------------------------------
    # DISPLAY 1: CALL SUMMARY
    # --------------------------------------------------

    st.subheader("📝 Call Summary")

    # Get the three summary points generated by AI
    summary = result.get("summary", [])

    # Display each summary point
    for point in summary:
        st.write(f"• {point}")

    # --------------------------------------------------
    # DISPLAY 2: QUALITY CHECKLIST
    # --------------------------------------------------

    st.subheader("✅ Quality Checklist")

    # Get the checklist from the AI result
    checklist = result.get("checklist", {})

    # Define the five quality criteria
    criteria = [
        "greeting",
        "verification",
        "empathy",
        "resolution",
        "closing"
    ]

    # Display each criterion and its verified score
    for criterion in criteria:

        # Get the result for the current criterion
        item = checklist.get(criterion, {})

        # Read the verified Yes or No score
        score = item.get("score", "No")

        # Read the supporting transcript quote
        evidence = item.get("evidence", "")

        # Display the criterion name and score
        st.write(f"**{criterion.title()}: {score}**")

        # Display the evidence if available
        if score == "Yes" and evidence:
            st.caption(f'Evidence: "{evidence}"')
        else:
            st.caption("No valid supporting quote found.")

    # --------------------------------------------------
    # DISPLAY 3: COACHING TIP
    # --------------------------------------------------

    st.subheader("💡 Agent Coaching Tip")

    # Get the improvement suggestion generated by AI
    coaching_tip = result.get(
        "coaching_tip",
        "No coaching suggestion available."
    )

    # Display the coaching suggestion
    st.info(coaching_tip)
