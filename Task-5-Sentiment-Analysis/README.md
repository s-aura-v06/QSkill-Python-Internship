# Sentiment Analyzer

A simple and responsive web application that analyzes the sentiment of
user-entered text and classifies it as **Positive**, **Negative**, or
**Neutral**.

The application is built using Python, Flask, and TextBlob. It also
displays the text's polarity and subjectivity scores.

## Features

-   Enter text and analyze its sentiment.
-   Classifies text as Positive, Negative, or Neutral.
-   Displays polarity and subjectivity scores.
-   Responsive user interface for desktop, tablet, and mobile screens.
-   Automatically scrolls to the result after analysis.

## Technologies Used

-   **Python** --- application logic
-   **Flask** --- web framework
-   **TextBlob** --- sentiment analysis
-   **HTML5** --- page structure
-   **CSS3** --- styling and responsive layout

## Project Structure

``` text
Sentiment_Analysis/
├── app.py
├── test.py
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── venv/
```

## How to Run the Project

### 1. Open the project folder

Open the `Sentiment_Analysis` folder in Visual Studio Code.

### 2. Create a virtual environment

``` powershell
python -m venv venv
```

### 3. Activate the virtual environment

``` powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install the required packages

``` powershell
pip install Flask textblob
```

### 5. Run the application

``` powershell
python app.py
```

### 6. Open the application

Open this address in your browser:

``` text
http://127.0.0.1:5000
```

## How Sentiment Analysis Works

The application uses TextBlob to calculate two scores:

-   **Polarity:** Indicates whether the text is positive or negative.
    Its value ranges from `-1` to `+1`.
-   **Subjectivity:** Indicates how subjective or opinion-based the text
    is. Its value ranges from `0` to `1`.

The application classifies the sentiment using the polarity score:

  Polarity condition   Sentiment
  -------------------- -----------
  Greater than 0       Positive
  Less than 0          Negative
  Equal to 0           Neutral

## Testing

The application was tested with positive, negative, neutral,
long-paragraph, and multiple-sentence inputs. The interface was also
checked on different screen sizes.

## Note

TextBlob provides an automated, general-purpose sentiment estimate. It
may not correctly understand every context, sarcasm, or complex
expression.

## Author

**Saurav Chavan**

Python \| Flask \| TextBlob
