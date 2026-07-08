TeamSync - Smart Trainee Team Matcher


Submitted By
Name: Vaibhav Bisht

Project Title: TeamSync - Smart Trainee Team Matcher

Technology Used: HTML, CSS, JavaScript, FastAPI, PostgreSQL, Docker

GitHub Repository: https://github.com/vaibhavb10/TeamWise















Table of Contents
•	Introduction

•	Project Overview and Objective

•	Problem Statement and Solution

•	Tech Stack and Architecture

•	Docker Setup and Project Structure

•	Main Features

•	Matching and Team Assignment Logic

•	Database Design

•	API Endpoints

•	Installation and Run Instructions

•	Testing and Screenshots

•	Business Use Case

•	Limitations and Future Scope

•	Conclusion

•	Author Details
1. Introduction
TeamSync is a web-based application that uses intelligent trainee team matching to enable organizations to create appropriate trainee teams, and provides insights on project needs and trainee profiles.
Manual assigning of a batch of trainees to certain projects can often be time consuming and at times unbalanced during training programs, internship batches and corporate onboarding programs. Some teams might have an excess of similar trainees whereas other teams may be missing key roles or technical skill.
TeamSync however has the solution using a score based matching. The system matches available but active teams that can be working on a particular project using variables like trainee skills, preferred role, maximum communication levels, domain interest level (subjective), also taking experience level and availability status into account.
This project is implemented as a full-stack web application and using docker-compose for containerization. The project components like frontend, backend and database are run in separate containers which makes it easy to deploy them.

2. Project Overview
TeamSync is A project based trainee team matcher You can add trainee details, project requirements, team generation and you can assign teams to the projects.
User can generate teams either for general purposes or based on a given project.
General team generation builds balanced teams with respect to role diversity, skill diversity, communication level and team size.
In project-based team generation, trainees are suggested based on the domain of a project and the essential roles in it — as well as team-size and experience requirement.

3. Project Objective
The main objective of TeamSync is to automate and improve the trainee team allocation process.
The objectives of the project are:
•	To reduce manual effort in team formation. 
•	To create balanced trainee teams. 
•	To match trainees with suitable projects. 
•	To avoid assigning already assigned trainees again. 
•	To maintain trainee and project records in a database. 
•	To provide an easy-to-use web interface. 
•	To run frontend, backend, and database in separate Docker containers. 
•	To make the project plug-and-play using Docker Compose.

4. Problem Statement
In many organizations, training programs, and internship batches, trainees are assigned to projects manually. This process can create multiple issues.
Some common problems are:
•	Manual team allocation takes time. 
•	Some teams may have repeated skills but lack important roles. 
•	Some projects may not get trainees with required skills. 
•	Already assigned trainees may be assigned again by mistake. 
•	Role balance may not be considered properly. 
•	Communication level and experience may not be considered. 
•	Trainee availability is difficult to track manually. 
•	Manual checking of trainee profiles is inefficient. 
TeamSync solves these problems by automating the team recommendation and assignment process.

5. Proposed Solution
TeamSync provides a web-based solution where users can manage trainees and projects from a simple interface.
The system allows users to:
•	Add trainee details. 
•	View all trainee records. 
•	Edit trainee information. 
•	Delete trainee records. 
•	Search trainees by name or skill. 
•	Filter trainees by preferred role. 
•	Add project details. 
•	View project records. 
•	Generate general trainee teams. 
•	Generate project-based recommended teams. 
•	Assign a team to a project. 
•	Track trainee availability and current project. 
The backend calculates trainee suitability based on a scoring system and recommends the best available trainees for a project.

6. Tech Stack Used
Frontend
•	HTML 
•	CSS 
•	JavaScript 
•	Nginx 
The frontend is used to create the user interface. It allows users to interact with the system, add trainees, add projects, generate teams, and assign teams.
Nginx is used to serve the frontend files inside a Docker container.

Backend
•	Python 
•	FastAPI 
•	SQLAlchemy 
•	Pydantic 
FastAPI is used to build the backend REST APIs. It handles trainee management, project management, team generation logic, and team assignment.
SQLAlchemy is used for database interaction. Pydantic is used for request validation.



Database
•	PostgreSQL 
PostgreSQL is used to store trainee and project data permanently.

Containerization
•	Docker 
•	Docker Compose 
Docker is used to containerize the application. Docker Compose is used to run the frontend, backend, and database together using one command.

7. System Architecture
The system follows a three-container architecture.
Frontend Container → Backend Container → Database Container

Frontend Container
The frontend container serves the user interface using Nginx. It contains HTML, CSS, and JavaScript files.
Users interact with the frontend through the browser.

Backend Container
The backend container runs the FastAPI application. It receives API requests from the frontend, processes them, applies team matching logic, and communicates with the database.

Database Container
The database container runs PostgreSQL. It stores trainee records, project records, availability status, and project assignment details.

Architecture Flow
1.	User opens the frontend application in the browser. 
2.	User performs an action such as adding a trainee or generating a team. 
3.	Frontend sends an API request to the backend. 
4.	Backend processes the request. 
5.	Backend reads or updates data in PostgreSQL. 
6.	Backend sends the response back to the frontend. 
7.	Frontend displays the result to the user. 

8. Docker Container Setup
The project uses Docker Compose to run the complete application.
There are three main containers:
Container	Description	Port
Frontend Container	Serves UI using Nginx	3000
Backend Container	Runs FastAPI application	8000
Database Container	Runs PostgreSQL database	5432
The complete application can be started using:
docker compose up --build
This command builds and starts all services together.
The frontend, backend, and database are connected through a Docker network.

9. Project Structure
teamsync-trainee-matcher/
backend/
•	main.py 
•	Dockerfile 
•	requirements.txt 
•	data/ 
o	trainees_seed.json 
frontend/
•	index.html 
•	style.css 
•	script.js 
•	Dockerfile 
•	nginx.conf 
docker-compose.yml
README.md
.gitignore

Explanation of Important Files
backend/main.py
This file contains the FastAPI backend application. It includes API routes, database models, trainee management, project management, team generation logic, and team assignment logic.

backend/Dockerfile
This file is used to build the backend Docker container.

backend/requirements.txt
This file contains Python dependencies required by the backend.

frontend/index.html
This file contains the structure of the frontend web page.

frontend/style.css
This file contains the styling of the web application.

frontend/script.js
This file contains frontend logic such as API calls, trainee display, project display, team generation, and assignment actions.

frontend/Dockerfile
This file is used to build the frontend Docker container.

frontend/nginx.conf
This file configures Nginx to serve frontend files and proxy API requests to the backend.

docker-compose.yml
This file defines and runs the frontend, backend, and database containers together.

10. Main Features
Trainee Management
The application allows users to manage trainee records.
Users can:
•	Add new trainees. 
•	View all trainees. 
•	Edit trainee details. 
•	Delete trainees. 
•	Search trainees by name or skill. 
•	Filter trainees by preferred role. 
Each trainee contains the following details:
•	Name 
•	Skills 
•	Preferred role 
•	Communication level 
•	Domain interest 
•	Availability status 
•	Current project 
•	Experience level 
Project Management
The application allows users to manage project records.
Users can:
•	Add new projects. 
•	View all projects. 
•	Generate project-based teams. 
•	Assign teams to projects. 
Each project contains the following details:
•	Project name 
•	Project domain 
•	Required skills 
•	Required roles 
•	Team size 
•	Required experience level 
•	Project status 

General Team Generation
The system can generate general trainee teams based on:
•	Skill diversity 
•	Role balance 
•	Communication level 
•	Team size 
The generated general teams can also be assigned to a selected project.

Project-Based Team Generation
The system can generate a recommended team for a specific project based on:
•	Project domain 
•	Required skills 
•	Required roles 
•	Team size 
•	Experience requirement 
•	Trainee availability 

Team Assignment
The system supports assigning teams to projects.
After assignment:
•	Selected trainees are marked as Assigned. 
•	Their current project is updated. 
•	The project status is updated. 
•	Assigned trainees are not recommended again for another project. 

11. Matching Logic
TeamSync uses a scoring-based matching approach to recommend suitable trainees for a project.
The system calculates a match score for each available trainee based on project requirements.
Matching Criteria
Criteria	Maximum Score
Skill Match	40
Role Match	25
Domain Match	15
Experience Match	10
Communication Level	10
Explanation of Criteria
Skill Match
The system compares trainee skills with project required skills. The more required skills a trainee has, the higher the skill score.

Role Match
The system checks whether the trainee’s preferred role matches one of the required project roles.

Domain Match
The system checks whether the trainee’s domain interest matches the project domain.

Experience Match
The system checks whether the trainee’s experience level matches the project’s required experience level.

Communication Level
The system considers the trainee’s communication level to support balanced team formation.
The highest-scoring available trainees are selected for the recommended team.

12. Team Generation Process
TeamSync supports two types of team generation.

12.1 General Team Generation
General team generation is used when the user wants to generate balanced trainee teams without selecting a specific project.
The system considers:
•	Skill diversity 
•	Role balance 
•	Communication level 
•	Team size 
Steps:
1.	User enters team size. 
2.	User clicks Generate Teams. 
3.	Backend fetches trainee data from the database. 
4.	System creates balanced teams. 
5.	Teams are displayed on the frontend. 
6.	User can assign a generated team to a selected project. 

12.2 Project-Based Team Generation
Project-based team generation is used when the user wants to generate a team for a specific project.
Steps:
1.	User adds project details. 
2.	User clicks View Projects. 
3.	User clicks Generate Team for a project. 
4.	Backend checks the selected project requirements. 
5.	Backend checks available trainees. 
6.	System calculates match score for each trainee. 
7.	Best matching trainees are selected. 
8.	Recommended team is displayed on the frontend. 
9.	User assigns the team to the project. 

13. Team Assignment Process
Team assignment is used to assign generated or recommended teams to projects.

Project-Based Assignment
In project-based assignment:
1.	User generates a recommended team for a project. 
2.	User clicks Assign Team. 
3.	Backend updates selected trainees as Assigned. 
4.	Backend updates current project for those trainees. 
5.	Backend updates project status as Assigned. 
General Team Assignment
In general team assignment:
1.	User generates general teams. 
2.	Each generated team has a project selection dropdown. 
3.	User selects a project. 
4.	User clicks Assign Team. 
5.	Backend assigns the complete generated team to the selected project. 
6.	Selected trainees are marked as Assigned. 
This allows flexibility because users can either rely on automatic project-based recommendation or manually assign a generated team to a selected project.

14. Database Design
The project uses PostgreSQL database.
There are two main database tables:
1.	Trainees table 
2.	Projects table 

14.1 Trainees Table
The trainees table stores trainee information.
Fields:
•	id 
•	name 
•	skills 
•	preferred_role 
•	communication_level 
•	domain_interest 
•	availability_status 
•	current_project 
•	experience_level 
14.2 Projects Table
The projects table stores project information.
Fields:
•	id 
•	project_name 
•	domain 
•	required_skills 
•	required_roles 
•	team_size 
•	experience_required 
•	project_status 

Database Purpose
The database is used to:
•	Store trainee records. 
•	Store project records. 
•	Track trainee availability. 
•	Track current project assignment. 
•	Store project assignment status. 
•	Support team recommendation logic. 

15. API Endpoints
Trainee APIs
Method	Endpoint	Description
GET	/trainees	View all trainees
POST	/add-trainee	Add a new trainee
PUT	/update-trainee/{trainee_id}	Update trainee details
DELETE	/delete-trainee/{trainee_id}	Delete a trainee
Project APIs
Method	Endpoint	Description
GET	/projects	View all projects
POST	/add-project	Add a new project
Team APIs
Method	Endpoint	Description
GET	/generate-teams	Generate general trainee teams
GET	/generate-project-team/{project_id}	Generate recommended team for a project
POST	/assign-project-team/{project_id}	Assign recommended team to a project
POST	/assign-custom-team-to-project	Assign a generally generated team to a selected project
Database API
Method	Endpoint	Description
GET	/db-test	Check database connection

16. Installation Requirements
Before running this project, the following software should be installed:
Docker Desktop
Docker Desktop is required to run the frontend, backend, and database containers.
Download link:
https://www.docker.com/products/docker-desktop/
Git
Git is required to clone the GitHub repository.
Download link:
https://git-scm.com/downloads

Code Editor
Any code editor can be used.
Recommended editor:
Visual Studio Code

17. How to Install the Project
Step 1: Clone the GitHub Repository
Open terminal or command prompt and run:
git clone https://github.com/YOUR-USERNAME/teamsync-trainee-matcher.git
Replace YOUR-USERNAME with the actual GitHub username.
Example:
git clone https://github.com/vaibhavbisht046/teamsync-trainee-matcher.git

Step 2: Go Inside the Project Folder
cd teamsync-trainee-matcher

Step 3: Check Project Files
The project folder should contain:
•	backend/ 
•	frontend/ 
•	docker-compose.yml 
•	README.md 
•	.gitignore 

18. How to Run the Application
Make sure Docker Desktop is open and running.
From the project root folder, run:
docker compose up --build
This command will build and start:
•	Frontend container 
•	Backend container 
•	PostgreSQL database container 
No separate manual installation of Python packages is required because dependencies are installed inside the Docker container.
No separate manual PostgreSQL setup is required because PostgreSQL runs inside Docker.

19. Application URLs
After the containers start successfully, open the following URLs in the browser.

Frontend Application
http://localhost:3000
This is the main web application.

Backend API Documentation
http://localhost:8000/docs
This opens FastAPI Swagger UI where backend APIs can be tested.

PostgreSQL Database
localhost:5432
Database details:
Database Name: teamsync
Username: postgres
Password: postgres




20. How to Stop the Application
To stop the running application, press:
Ctrl + C
Then run:
docker compose down
This stops and removes the running containers.

21. Testing Checklist
Before final submission, the following features should be tested:
•	Add trainee 
•	View trainees 
•	Edit trainee 
•	Delete trainee 
•	Search trainee by name or skill 
•	Filter trainee by role 
•	Add project 
•	View projects 
•	Generate general teams 
•	Generate project-based team 
•	Assign team to project 
•	Assign generally generated team to selected project 
•	Check assigned trainee status 
•	Check backend Swagger documentation 
•	Check Docker containers 
To check running containers, use:
docker compose ps
Expected containers:
•	teamsync-frontend 
•	teamsync-backend 
•	teamsync-db 

22. Screenshots

Screenshot 1: Home Page
 
Screenshot 2: Add Trainee Section

 




Screenshot 3: View Trainees Section
 

Screenshot 4: Add Project Section
 


Screenshot 5: View Projects Section
 

Screenshot 6: Generated Team Result



Screenshot 7: Backend Swagger 
 

Screenshot 8: Docker Containers Running
 


23. Business Use Case
TeamSync can be used in:
•	Internship programs 
•	Corporate training batches 
•	College project allocation 
•	Internal team formation 
•	Skill-based project assignment 
•	Onboarding programs 
The system reduces manual effort and helps create balanced and suitable teams.

24. Advantages of the Project
The main advantages of TeamSync are:
•	Saves time in team formation. 
•	Creates skill-balanced teams. 
•	Considers project requirements. 
•	Prevents repeated trainee assignment. 
•	Improves transparency in allocation. 
•	Stores data permanently in a database. 
•	Easy to run using Docker Compose. 
•	Frontend, backend, and database are separated. 
•	Provides clear API documentation using Swagger UI. 
•	Supports project-based and general team generation. 

25. Limitations
The current limitations of the project are:
•	No login system added. 
•	No role-based access control. 
•	No advanced AI or machine learning model used. 
•	Project assignment is based on scoring logic. 
•	No PDF or Excel export feature. 
•	No email notification feature. 
•	No advanced dashboard charts. 

26. Future Scope
Future improvements can include:
•	Admin login system. 
•	Trainee performance rating. 
•	Project priority level. 
•	Advanced AI-based recommendation. 
•	Export generated teams as PDF or Excel. 
•	Dashboard charts and analytics. 
•	Email notification after team assignment. 
•	Better UI with modern frontend framework. 
•	Role-based access control. 

27. Conclusion
TeamSync is a complete full-stack project that solves a real-world trainee team allocation problem.
The project provides trainee management, project management, team generation, and team assignment features. It uses a scoring-based matching system to recommend suitable trainees for projects.
The application is containerized using Docker Compose. The frontend, backend, and database run in separate containers, making the project easy to run and deploy.
Overall, TeamSync helps reduce manual effort, improves team balance, and supports better project allocation.



28. Author Details





29. Project Status
Core project completed.
Completed modules:
•	Frontend interface 
•	Backend APIs 
•	PostgreSQL database 
•	Docker setup 
•	General team generation 
•	Project-based team generation 
•	Team assignment logic 
•	Custom generated team assignment 
•	Trainee availability tracking 
•	README documentation 
•	GitHub upload 

30. Final Demo Explanation
TeamSync is a Dockerized full-stack web application that helps generate and assign trainee teams based on project requirements, trainee skills, preferred roles, communication level, domain interest, experience, and availability.
The application has three separate containers:
•	Frontend container served using Nginx 
•	Backend container built using FastAPI 
•	PostgreSQL database container 
The project can be started using a single command:
docker compose up --build
After running the command, the frontend can be accessed at:
http://localhost:3000
The backend Swagger documentation can be accessed at:
http://localhost:8000/docs
This makes the project easy to run, test, and demonstrate.




