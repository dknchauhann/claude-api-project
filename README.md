# Claude API Chat Application

A Python-based chat application that interfaces with Anthropic's Claude API to create an interactive conversational experience.

## Features

- Interactive command-line interface for chatting with Claude
- Proper error handling for API responses
- Environment-based configuration for secure API key management
- Unit tests for core functionality

## Prerequisites

- Python 3.x
- An Anthropic API key for Claude

## Installation

1. Clone the repository:
```bash
git clone [your-repository-url]
cd claude-api-project
```

2. Create a virtual environment and activate it:
```bash
python -m venv .venv
# On Windows:
.venv\Scripts\activate
# On Unix or MacOS:
source .venv/bin/activate
```

3. Install the required packages:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root and add your Claude API key:
```
CLAUDE_API_KEY=your-api-key-here
```

## Usage

Run the main application:
```bash
python src/main.py
```

Run the tests:
```bash
python src/test_main.py
```

## Project Structure

```
claude-api-project/
├── .env                    # Environment variables (not in repo)
├── requirements.txt        # Project dependencies
├── README.md              # Project documentation
└── src/
    ├── main.py            # Main application code
    ├── config.py          # Configuration management
    └── test_main.py       # Unit tests
```

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.