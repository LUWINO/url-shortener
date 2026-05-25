# URL Shortener

A simple URL shortener application built with Flask and SQLAlchemy.It uses secrets to generate short codes for each URL.

## Getting Started

To get started, clone the repository and install the required dependencies:

```bash
git clone https://github.com/LUWINO/url-shortener.git
cd url-shortener

# virtual environment setup
python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Usage

To run the application, use the following command:

```bash
python run.py
```

This will start the Flask development server and you can access the application at `http://localhost:5000`.

## Testing

To run the tests, use the following command:

```bash
pytest
```

This will run the tests and display the results.

## Deployment

To deploy the application, you can use a WSGI server like Gunicorn or uWSGI. Here's an example configuration for Gunicorn:

```bash
gunicorn app:app
```

Make sure to set the `FLASK_APP` environment variable to the name of your Flask application.

## Contributing

Contributions are welcome! If you find any issues or have suggestions for improvements, please open an issue or submit a pull request on the GitHub repository.

## License

This project is licensed under the MIT License.