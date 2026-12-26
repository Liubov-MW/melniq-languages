# MelnIQ Languages

## Project Description

MelnIQ Languages (formerly Deutsch AI) is a multilingual language learning application developed with Python, designed to support personalized AI-assisted learning.

## Current Features

- Vocabulary search
- Article training
- Error explanations
- Score calculation 
- Percentage calculation

## Technologies

- Python
- JSON
- Git/GitHub

## Project Structure

- `backend/` - Python application code
- `content/` - Learning content and vocabulary
- `docs/` - Project documentation
- `scripts/` - Utility scripts

## How to Run

Run the vocabulary search program from the project root directory:
```bash 
python backend/app/practice_day17.py
```


## Planned Features

- Deutschkurs
- Wortschatz
- Grammatik
- Übungen
- AI-Tutor
- Sprechen
- Prüfungen
- Deutsch im Beruf
- Bewerbung
- Fortschritt

## Development Progress

### Day 17 — Vocabulary Search and Testing

- Improved partial-word vocabulary search.
- Added case-insensitive search using lower().
- Added whitespace handling using strip().
- Added validation for empty search queries.
- Created five automated tests using assert.
- All five tests passed successfully.

### Day 19 – Vocabulary Management

- Implemented vocabulary entry creation.
- Added duplicate prevention.
- Reused existing vocabulary search functionality.
- All 3 new tests passed successfully.

### Day 20 – Vocabulary Data Validation

- Implemented validation of vocabulary records.
- Added data type validation using isinstance().
- Added safe dictionary value retrieval using get().
- Rejected empty words, whitespace-only input, and invalid data types.
- Preserved existing duplicate prevention functionality.
- Created 8 additional automated tests.
- All 16 current regression and validation tests passed successfully.

### Next Steps

- Implement vocabulary editing and deletion.
- Improve multilingual vocabulary management.
- Support words with multiple meanings.
- Expand automated testing.

## Current Development Status

Version 0.1 — Prototype in active development.
