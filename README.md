
# AI Agent for Healthcare Appointment Scheduling Assistant

This project is a web-based chatbot that assists users in scheduling healthcare appointments. It uses a conversational AI to understand user preferences and availability, and suggests optimal appointment slots.

## Features

-   Chatbot interface for scheduling appointments.
-   Handles both new and follow-up appointments.
-   Provides a list of doctors and their specializations.
-   Checks doctor availability and books appointments.
-   Generates appointment confirmations.

## Tech Stack

-   **Backend:** Python, FastAPI, LangChain, OpenAI
-   **Frontend:** React, TypeScript, Material-UI
-   **Database:** JSON files for storing doctor and availability data.

## Getting Started

### Prerequisites

-   Python 3.9+
-   Node.js and npm
-   OpenAI API Key

### Installation

**Backend:**

```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**

```bash
cd frontend
npm install
```

### Running the Application

**Backend:**

```bash
cd backend
uvicorn app.main:app --reload
```

**Frontend:**

```bash
cd frontend
npm start
```
