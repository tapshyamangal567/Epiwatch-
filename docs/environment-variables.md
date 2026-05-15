# 🔧 Environment Variables

Create a `.env` file inside the `backend/` folder.
You can copy the example file:

cp .env.example .env

## Required Variables

| Variable | Description | Example |
|---|---|---|
| SECRET_KEY | App secret key for security | mysecretkey123 |
| PYTHON_ENV | Environment mode | development |
| PORT | Backend server port | 8000 |

## Optional Variables

| Variable | Description | Default |
|---|---|---|
| DEBUG | Enable debug mode | False |
| ALLOWED_ORIGINS | CORS allowed origins | http://localhost:5173 |

## Notes
- Never commit your .env file to GitHub
- The .env.example file is safe to commit — it has no real values
- Restart the server after changing any environment variable