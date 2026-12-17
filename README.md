# DataQuality AI

**AI-powered dataset quality investigation.** Upload a CSV or Excel file and DataQuality AI finds data-quality problems, scores the dataset from 0 to 100, explains the issues in plain English, helps you clean a copy of the data, and exports the results.

## Features

- Upload CSV and Excel (.xlsx) files, with validation for wrong types, empty files and corrupted files
- Automatic profiling: data types, missing values, unique counts, statistics, distributions
- Missing-value detection with recommended handling (mean, median, mode, manual review)
- Duplicate detection with group IDs and selectable removal
- Outlier detection with IQR, Z-score and Isolation Forest (flagged only, never removed automatically)
- Validation: invalid emails, inconsistent categories, unexpected negatives, mixed date formats, custom rules
- Transparent 0 to 100 quality score (completeness, uniqueness, validity, consistency)
- AI assistant (local LLM through Ollama) that explains findings and answers questions
- Data cleaning on a separate copy, with a change log
- Before-and-after comparison with Plotly charts
- Export cleaned CSV and Excel files, plus Markdown and Excel reports

## Tech stack

Python, Pandas, NumPy, scikit-learn, Streamlit, Plotly, OpenPyXL, Ollama (Llama 3.2). All free and open source.

## Project structure

```
DataQuality-AI/
├── app.py                  Home page: upload and preview
├── config.py               All settings in one place
├── requirements.txt
├── modules/
│   ├── data_loader.py      Safe CSV/Excel loading
│   ├── data_profiler.py    Structure and statistics
│   ├── missing_values.py   Missing values and recommendations
│   ├── duplicate_detector.py
│   ├── outlier_detector.py IQR, Z-score, Isolation Forest
│   ├── data_validator.py   Emails, dates, categories, custom rules
│   ├── quality_score.py    Transparent scoring
│   ├── data_cleaner.py     Cleaning on a copy
│   ├── comparison.py       Before and after
│   ├── ai_assistant.py     LLM providers and number guard
│   ├── report_generator.py Exports and reports
│   └── state.py            Shared Streamlit state
├── pages/                  Overview, Profiling, Quality Issues,
│                           AI Investigation, Cleaning, Comparison, Export
├── sample_data/
└── tests/                  96 automated tests
```

## How the quality score works

```
Overall = sum of (dimension score x weight)

Completeness  30%   filled cells / all cells
Uniqueness    20%   (rows - duplicate copies) / rows
Validity      30%   1 - invalid cells / cells checked
Consistency   20%   1 - inconsistent cells / cells checked
```

If a dimension does not apply (for example, no email or date columns), its weight is redistributed to the others. The app shows each dimension's score, weight and points, and the points add up to the overall score.

The score counts problem cells out of all cells, so a few problems in a large table can still give a high score. Read it together with the issue counts.

## How the AI stays honest

1. Python calculates every statistic and builds a structured findings dictionary.
2. The LLM receives only those findings plus strict rules.
3. A checker extracts every number in the answer and compares it with the findings. Unsupported numbers trigger a warning.
4. If Ollama or the API is unavailable, the app shows a rule-based summary instead of crashing.

The AI layer is provider-agnostic. Switch between Ollama and any OpenAI-compatible API in `config.py`.

## Setup (Windows, PowerShell)

```
git clone <your-repo-url>
cd DataQuality-AI
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run once: `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

**Optional AI assistant:** install Ollama from ollama.com, then run `ollama pull llama3.2`. Everything except the AI page works without it.

## Run the tests

```
python -m pytest tests -q
```

## Design decisions

- The original dataset is never modified. Cleaning always works on a copy.
- Outliers are flagged, not removed, because they can be valid observations.
- Cleaning does not guess invalid emails, impossible values or unreadable dates.
- Nothing is hardcoded to one dataset. Column roles are detected from names and contents.

## Limitations

- Single-user, in-memory app with no database
- Only Isolation Forest is a trained ML model; the rest is statistics and rules
- Small local models can miss details, which is why the number checker exists
- Date and email checks cover common formats only

## Author
Athul VS
GitHub:http://github.com/Athul482
LinkedIn:www.linkedin.com/in/athul-vs-837a02264


