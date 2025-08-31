# Healthcare Backend

A Django-based backend system for a healthcare application that allows users to register, log in, and manage patient and doctor records securely.

## Features

- **User Authentication**: JWT-based authentication system
- **Patient Management**: CRUD operations for patient records
- **Doctor Management**: CRUD operations for doctor records
- **Patient-Doctor Mapping**: Assign doctors to patients
- **Secure API**: Protected endpoints with proper permissions
- **PostgreSQL Database**: Robust data storage

## Technology Stack

- **Backend**: Django 5.2.5
- **API Framework**: Django REST Framework 3.16.1
- **Authentication**: djangorestframework-simplejwt 5.5.1
- **Database**: PostgreSQL
- **Python**: 3.8+

## Setup Instructions

### Prerequisites

1. Python 3.8 or higher
2. PostgreSQL database
3. Virtual environment (recommended)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd healthcare-backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure database in `healthcare/settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'healthcare_db',
        'USER': 'postgres',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432'
    }
}
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser (optional):
```bash
python manage.py createsuperuser
```

7. Run the development server:
```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## API Endpoints

### Authentication

- **POST** `/api/auth/register/` - Register a new user
  - Body: `{"username": "user", "email": "user@example.com", "password": "password"}`
- **POST** `/api/auth/login/` - Login and get JWT token
  - Body: `{"username": "user", "password": "password"}`
- **POST** `/api/auth/token/refresh/` - Refresh JWT token

### Patient Management

- **POST** `/api/patients/` - Create a new patient (Authenticated)
- **GET** `/api/patients/` - List all patients for authenticated user
- **GET** `/api/patients/<id>/` - Get specific patient details
- **PUT** `/api/patients/<id>/` - Update patient details
- **DELETE** `/api/patients/<id>/` - Delete patient record

### Doctor Management

- **POST** `/api/doctors/` - Create a new doctor (Authenticated)
- **GET** `/api/doctors/` - List all doctors
- **GET** `/api/doctors/<id>/` - Get specific doctor details
- **PUT** `/api/doctors/<id>/` - Update doctor details
- **DELETE** `/api/doctors/<id>/` - Delete doctor record

### Patient-Doctor Mapping

- **POST** `/api/mappings/` - Assign doctor to patient (Authenticated)
- **GET** `/api/mappings/` - List all mappings for authenticated user
- **GET** `/api/mappings/?patient=<id>` - Get doctors for specific patient
- **DELETE** `/api/mappings/<id>/` - Remove doctor from patient

## Data Models

### User
- Django's built-in User model
- Username, email, password

### Patient
- Name, age, gender, address, phone
- Created by (User reference)
- Created timestamp

### Doctor
- Name, email, specialization, phone
- Created timestamp

### PatientDoctorMapping
- Patient and Doctor references
- Assigned by (User reference)
- Assignment timestamp

## Security Features

- JWT authentication for all protected endpoints
- User ownership validation for patient records
- Proper permission classes implementation
- CSRF protection enabled
- Secure password validation

## Testing

Test the API endpoints using tools like:
- Postman
- cURL
- Insomnia
- Django's built-in test client

## Environment Variables

The project uses `python-decouple` for configuration management. You can create a `.env` file in the project root:

```env
SECRET_KEY=your_secret_key
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License. 