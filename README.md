# Django REST API "Courses" Test Project

This Django project serves as a testbed for developing RESTful APIs to manage courses. It provides endpoints to perform CRUD (Create, Read, Update, Delete) operations on courses.

## Tech Stack

- Django framework
- Django REST Framework

## Local Setup

1. Clone the repository:
    ```bash
    git clone https://github.com/Ansarimajid/Courses.git
    ```

2. Navigate to the project directory:
    ```bash
    cd Courses
    ```

3. Create and activate a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # for Linux/macOS
    .\venv\Scripts\activate   # for Windows
    ```

4. Install required dependencies:
    ```bash
    pip install -r requirements.txt
    ```

5. Run migrations:
    ```bash
    python manage.py migrate
    ```

6. Start the development server:
    ```bash
    python manage.py runserver
    ```

7. Access the API endpoints at `http://127.0.0.1:8000/api/courses/` in your web browser or API testing tool.

## API Endpoints

- **GET** `/api/courses/`: Retrieve a list of all courses.
- **POST** `/api/courses/`: Create a new course.
- **GET** `/api/courses/<course_id>/`: Retrieve details of a specific course.
- **PUT** `/api/courses/<course_id>/`: Update details of a specific course.
- **DELETE** `/api/courses/<course_id>/`: Delete a specific course.

## Usage

After setting up the project locally, you can interact with the API using tools like Postman, cURL, or any other API testing client. Use the provided endpoints to perform CRUD operations on courses as needed.

## Contributing

Contributions to this project are welcome! If you'd like to contribute, please follow these steps:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -am 'Add some feature'`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Create a new Pull Request.

## License

This project is licensed under the [MIT License](LICENSE).
