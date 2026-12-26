# WhatsApp Chat Analysis

An interactive data analytics application built with Python and Streamlit to explore, analyse and visualise WhatsApp chat conversations.

## Project Overview

This project transforms exported WhatsApp chat conversations into meaningful insights through data preprocessing, exploratory data analysis (EDA) and interactive visualisations.

Users can upload their exported WhatsApp `.txt` chat file, select individual participants or analyse the entire group, and explore communication patterns through an interactive dashboard.

## Key Features

- **Chat Statistics:** Total messages, words, media shared and links.
- **User Activity Analysis:** Identify the most active participants.
- **Word Frequency Analysis:** Discover frequently used words.
- **Emoji Analysis:** Explore emoji usage and frequency.
- **Monthly Timeline:** Understand monthly messaging trends.
- **Daily Timeline:** Track daily communication activity.
- **Activity Map:** Identify the busiest days and months.
- **Activity Heatmap:** Explore communication patterns by day and hour.
- **Individual Analysis:** Filter insights by participant.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming and data processing |
| Pandas | Data manipulation and analysis |
| Streamlit | Interactive dashboard |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Regular Expressions | Chat parsing and preprocessing |
| URLExtract | Extracting shared links |
| Emoji | Emoji identification and analysis |

## Project Structure

```text
Whatsapp-Chat-analysis/
│
├── Chat_analysis/
│   ├── whatsapp.py
│   ├── helper.py
│   ├── preprocessor.py
│   └── stop_hinglish.txt
    ├── requirements.txt
    ├── .gitignore
    └── README.md
│

```

## Data Processing Workflow

1. Upload an exported WhatsApp chat file.
2. Extract timestamps, participants and messages.
3. Clean and transform the chat data using Pandas.
4. Generate analytical metrics.
5. Visualise communication patterns through Streamlit.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jigskansara2809-eng/Whatsapp-Chat-analysis.git
```

### 2. Navigate to the project folder

```bash
cd Whatsapp-Chat-analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run Chat_analysis/whatsapp.py
```

## Future Improvements

- Advanced sentiment analysis.
- Improved multilingual text processing.
- Interactive Plotly visualisations.
- More robust support for different WhatsApp export formats.
- Deployment as a publicly accessible web application.

## Privacy

Use chat exports only when you have appropriate permission to analyse their contents. Avoid publishing private conversations or personally identifiable information.

## Author

**Jigaar Kannssara**

GitHub: [jigskansara2809-eng](https://github.com/jigskansara2809-eng)

Project: [WhatsApp Chat Analysis](https://github.com/jigskansara2809-eng/Whatsapp-Chat-analysis)
