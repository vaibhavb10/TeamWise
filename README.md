# TeamSync - Smart Trainee Team Matcher

TeamSync is a project-based trainee team matching web application. It helps an organization create suitable trainee teams based on project requirements, trainee skills, preferred roles, communication level, experience, domain interest, and availability status.

The project is designed as a full-stack web application with separate frontend, backend, and database containers using Docker Compose.

---

## Project Objective

In training programs or internship batches, assigning trainees manually to projects can be time-consuming and unbalanced. Some teams may have too many trainees with the same role, while others may lack important skills.

TeamSync solves this problem by recommending suitable teams for a project using a scoring-based matching system.

---

## Why This Project Was Chosen

This project was chosen because team formation is a common real-world problem in companies, training programs, and internship environments. Instead of manually checking every trainee profile, this system helps generate better teams by considering important factors such as:

- Required project skills
- Required project roles
- Trainee availability
- Current project assignment
- Domain interest
- Communication level
- Experience level

---

## Key Features

- Add new trainees
- View all trainees
- Edit trainee details
- Delete trainees
- Search trainees by name or skill
- Filter trainees by preferred role
- Add new projects
- View all projects
- Generate general trainee teams
- Generate project-based recommended teams
- Assign selected team to a project
- Track trainee availability status
- Track current project assignment
- PostgreSQL database integration
- Docker-based setup for easy deployment
- Assign a generally generated team to a selected project
- Project-wise team assignment
- Prevent already assigned trainees from being recommended again
- Docker Compose based plug-and-play setup

---

## Special Feature

The special feature of this project is project-based team generation.

Instead of only dividing trainees randomly or equally, TeamSync checks the actual project requirements and recommends trainees based on:

- Skill match
- Role match
- Domain match
- Experience match
- Communication score
- Availability status

This makes the team recommendation more realistic and useful for business or training environments.

---

## Tech Stack

### Frontend

- HTML
- CSS
- JavaScript
- Nginx

### Backend

- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Database

- PostgreSQL

### Containerization

- Docker
- Docker Compose

---

## Project Structure

```text
teamsync-trainee-matcher/
│
├── backend/
│   ├── main.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── data/
│       └── trainees_seed.json
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   ├── Dockerfile
│   └── nginx.conf
│
├── docker-compose.yml
└── README.md

---

---

## Installation Requirements

Before running this project, make sure the following software is installed on your system.

### 1. Docker Desktop

Docker Desktop is required to run the frontend, backend, and PostgreSQL database containers.

Download Docker Desktop from:

```text
https://www.docker.com/products/docker-desktop/
```

After installation, open Docker Desktop and keep it running in the background.

### 2. Git

Git is required to clone the project repository from GitHub.

Download Git from:

```text
https://git-scm.com/downloads
```

### 3. Code Editor

You can use any code editor to view or edit the project files.

Recommended editor:

```text
Visual Studio Code
```

---

## How to Install the Project Files

### Step 1: Clone the GitHub Repository

Open terminal or command prompt and run:

```bash
git clone https://github.com/vaibhavb10/teamsync-trainee-matcher.git
```

### Step 2: Go inside the project folder

```bash
cd teamsync-trainee-matcher
```

### Step 3: Check the project files

The project folder should contain:

```text
backend/
frontend/
docker-compose.yml
README.md
.gitignore
```

---

## How to Run the Application

Make sure Docker Desktop is open and running before executing the command.

From the main project folder, run:

```bash
docker compose up --build
```

This command will build and start all required containers:

- Frontend container
- Backend container
- PostgreSQL database container

No separate manual installation of Python packages is required because all backend dependencies are installed inside the Docker container.

No separate manual PostgreSQL setup is required because the database runs inside Docker.

---

## Application URLs

After the containers start successfully, open these URLs in your browser.

### Frontend Application

```text
http://localhost:3000
```

This is the main TeamSync web application where users can:

- Add trainees
- View trainees
- Edit trainee details
- Delete trainees
- Search and filter trainees
- Add projects
- View projects
- Generate general teams
- Generate project-based teams
- Assign teams to projects

### Backend API Documentation

```text
http://localhost:8000/docs
```

This opens the FastAPI Swagger UI where all backend APIs can be tested.

### PostgreSQL Database

The PostgreSQL database runs inside Docker on:

```text
localhost:5432
```

Database details used in Docker Compose:

```text
Database Name: teamsync
Username: postgres
Password: postgres
```

---

## How to Stop the Application

To stop the running application, press:

```text
Ctrl + C
```

Then run:

```bash
docker compose down
```

This will stop and remove the running containers.

---

## Quick Start

For a new user, the complete process is:

```bash
git clone https://github.com/YOUR-USERNAME/teamsync-trainee-matcher.git
cd teamsync-trainee-matcher
docker compose up --build
```

Then open:

```text
http://localhost:3000
```

---

## How the Matching System Works

TeamSync uses a scoring-based matching approach to recommend suitable trainees for a project.

### Project Inputs

The user enters:

- Project name
- Project domain
- Required skills
- Required roles
- Team size
- Required experience level

### Trainee Data

Each trainee has:

- Name
- Skills
- Preferred role
- Communication level
- Domain interest
- Availability status
- Current project
- Experience level

### Matching Criteria

The system gives a matching score based on the following criteria:

| Criteria | Maximum Score |
|---|---:|
| Skill Match | 40 |
| Role Match | 25 |
| Domain Match | 15 |
| Experience Match | 10 |
| Communication Level | 10 |

The highest scoring available trainees are recommended for the project.

---

## General Team Generation

Apart from project-based matching, the system can also generate general teams.

General team generation considers:

- Skill diversity
- Role balance
- Communication level
- Team size

After generating general teams, the user can select a project from the dropdown and assign the complete generated team to that project.

---

## Main API Endpoints

### Trainee APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/trainees` | View all trainees |
| POST | `/add-trainee` | Add a new trainee |
| PUT | `/update-trainee/{trainee_id}` | Update trainee details |
| DELETE | `/delete-trainee/{trainee_id}` | Delete a trainee |

### Project APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/projects` | View all projects |
| POST | `/add-project` | Add a new project |

### Team Generation APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | `/generate-teams` | Generate general trainee teams |
| GET | `/generate-project-team/{project_id}` | Generate recommended team for a specific project |
| POST | `/assign-project-team/{project_id}` | Assign project-based recommended team to a project |
| POST | `/assign-custom-team-to-project` | Assign a generally generated team to a selected project |

### Database Test API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/db-test` | Check database connection |

---

## Docker Services

This project uses three Docker services:

| Service | Description | Port |
|---|---|---|
| frontend | User interface served using Nginx | 3000 |
| backend | FastAPI backend application | 8000 |
| db | PostgreSQL database | 5432 |

---

## Data Structures and Tools Used

### Data Structures

- List: Used to store and process trainee skills and required project skills.
- Dictionary/Object: Used to represent trainee and project data.
- Set: Used to calculate unique skills and roles.
- Table/Database Model: Used to store trainees and projects in PostgreSQL.

### Tools and Libraries

- FastAPI for backend API development
- SQLAlchemy for database interaction
- Pydantic for request validation
- PostgreSQL for persistent data storage
- HTML, CSS, and JavaScript for frontend
- Nginx for serving frontend files
- Docker and Docker Compose for containerization

---

## Example Workflow

1. Add trainees with skills, role, experience, domain interest, and availability.
2. Add a project with required skills, roles, domain, experience, and team size.
3. Click View Projects.
4. Click Generate Team.
5. The system recommends the best matching trainees.
6. Click Assign Team.
7. Assigned trainees are marked as unavailable for other projects.
8. General teams can also be generated and assigned to a selected project.

---

## Business Use Case

TeamSync can be used in:

- Training programs
- Internship batches
- Corporate onboarding
- College project allocation
- Internal team formation
- Skill-based project assignment

It reduces manual effort and helps create more balanced and suitable teams.

---

## Documentation

The backend code includes comments and docstrings for important logic such as:

- Project-based matching
- Trainee scoring
- Team generation
- Project assignment

This helps other developers understand how the recommendation system works.

---

## Future Improvements

- Add login system for admin users
- Add trainee performance rating
- Add project priority level
- Add advanced AI-based recommendation
- Export generated teams as PDF or Excel
- Add dashboard charts for project and trainee analytics

---

## Author

**Vaibhav Bisht**

Email: vaibhavbisht046@gmail.com  
LinkedIn: https://www.linkedin.com/in/vaibhav-bisht-94ba1a257

---

## Project Status

Core functionality completed.

Completed modules:

- Frontend interface
- Backend APIs
- PostgreSQL database
- Docker setup
- General team generation
- Project-based team generation
- Team assignment logic
- Custom generated team assignment
- Trainee availability tracking
- Docker Compose setup
- README documentation

---