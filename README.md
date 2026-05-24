# Closira AI Support Workflow

## Overview

This project is a Python-based AI customer support workflow for Bloom Aesthetics Clinic.

The workflow includes:
- FAQ answering
- Lead qualification
- Escalation detection
- Conversation summary generation

## Tech Stack

- Python
- Google Gemini API
- dotenv

## Setup Instructions

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create `.env`

```env
GEMINI_API_KEY=your_api_key
```

### Run Application

```bash
py main.py
```

## Project Structure

```text
workflow/
data/
prompts/
test_transcripts/
```

## Features

- SOP-grounded responses
- Hallucination prevention
- Escalation handling
- Structured lead qualification
- Conversation summaries

## Limitations

- CLI only
- Simple keyword-based escalation
- No persistent database