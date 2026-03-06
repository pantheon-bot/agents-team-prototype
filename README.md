# Agents Team Prototype

A collaborative AI agents team with three roles:
- **Issuer**: Creates and tracks GitHub issues
- **Developer**: Reads code and writes tests to implement fixes  
- **Reviewer**: Reads code and runs tests to validate changes

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env  # add your ANTHROPIC_API_KEY and GITHUB_TOKEN
python main.py
```
