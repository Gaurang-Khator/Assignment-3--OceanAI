# AI-Powered Document Authoring and Generation App

A full-stack web application for creating and generating documents using AI (Google Gemini API). Features user authentication, project management, interactive content refinement, and export to Word (.docx) or PowerPoint (.pptx).

## Features

- **User Authentication**: JWT-based login and registration
- **Project Management**: Create and manage document projects
- **Document Configuration**: Set up document type, topic, and structure
- **AI Content Generation**: Use Google Gemini API for intelligent content creation
- **Interactive Refinement**: Edit and refine generated content
- **Export Options**: Download as .docx or .pptx files

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy, SQLite
- **Frontend**: React, Axios
- **AI**: Google Gemini API
- **Document Generation**: python-docx, python-pptx

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 14+
- Google Gemini API key

### Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Fill in your API keys and secrets.

5. Run the backend:
   ```bash
   uvicorn app:app --reload
   ```
   The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```
   The app will be available at `http://localhost:3000`

## API Endpoints

- `POST /auth/register` - User registration
- `POST /auth/login` - User login
- `GET /projects` - Get user's projects
- `POST /projects` - Create new project
- `POST /generate` - Generate content using AI
- `POST /refine` - Refine generated content
- `POST /export` - Export document

## Environment Variables

Create a `.env` file in the backend directory with:

```
GEMINI_API_KEY=your_gemini_api_key
JWT_SECRET_KEY=your_jwt_secret
DATABASE_URL=sqlite:///./app.db
```

## Usage

1. Register/Login to the application
2. Create a new project
3. Configure document settings (type, topic, etc.)
4. Generate initial content using AI
5. Refine the content interactively
6. Export to .docx or .pptx

## Development

- Backend API docs available at `http://localhost:8000/docs` (Swagger UI)
- Frontend uses React with functional components and hooks
- Database migrations handled by SQLAlchemy

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT License
