**AI Chatbot Without Memory**

A simple AI chatbot project built with Streamlit for the user interface and Google Gemini for response generation. This version is a stateless chatbot, which means it does not maintain long-term memory across conversations and responds only to the current prompt provided by the user. 

Features
Streamlit-based chat interface with a styled background image and centered title layout. 
​

Integration with Google Generative AI (Gemini 2.5 Flash) for generating responses. 
​

Prompt input box with response generation button and loading spinner. 
​

Session-level chat history display inside the Streamlit app UI. 
​

Environment variable support for securely loading the Gemini API key. 

Basic exception handling for API or runtime errors. 
​

Project Structure
bash
.
├── ui.py                # Streamlit UI
├── agent.py             # Gemini API integration and chatbot logic
├── .env                 # Stores GEMINI_API_KEY
├── back.jpg             # Background image used in the UI
└── README.md            # Project documentation
How It Works
The application uses ui.py to render a Streamlit-based chatbot screen where the user enters a prompt and clicks Generate Response. The prompt is then passed to the chatwithagent() function, which is implemented in the agent file and sends the request to the Gemini model for text generation. 

The chatbot does not store persistent memory or user context beyond the current interaction. Although the Streamlit app shows chat history in the current session, the underlying model call is based on the latest prompt rather than an accumulated memory store. 

Prerequisites
Make sure the following are installed before running the project:

Python 3.9 or above

pip

A valid Google Gemini API key

Installation
Clone or download the project files.

Create and activate a virtual environment.

Install the required dependencies:

bash
pip install streamlit google-generativeai python-dotenv
Environment Setup
Create a .env file in the project root and add your Gemini API key:

text
GEMINI_API_KEY=your_api_key_here
If your code currently uses GEMINIAPIKEY, keep the variable name consistent in both the .env file and the Python code. 

Run the Application
Use the following command to start the Streamlit app:

bash
streamlit run ui.py
Then open the local URL shown in the terminal, usually:

bash
http://localhost:8501
Example Usage
Enter a prompt such as: Write test cases for login functionality

Click Generate Response

View the AI-generated answer in the chat history section

The agent file also includes a sample prompt for login-related test case generation. 
​

Limitations
No persistent memory across chats or users. 
​

No database or vector store integration for conversation recall. 
​

Session history is only displayed in the UI and is not used as model memory. 

API key naming should be standardized to avoid configuration issues. 

Suggested Improvements
Add real conversational memory using session context or a database.

Support multi-turn prompt chaining.

Add a sidebar for clearing chat history.

Add dependency management using requirements.txt.

Improve API key naming consistency, for example using GEMINI_API_KEY everywhere.

Add unit tests for the agent logic and UI behavior.

requirements.txt
You can create a requirements.txt file with:

text
streamlit
google-generativeai
python-dotenv
