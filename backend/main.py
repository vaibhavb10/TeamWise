"""
TeamSync - Smart Trainee Team Matcher

This backend is built using FastAPI and PostgreSQL.
It manages trainee data, project data, team generation,
and project-based team assignment.

The main purpose of this application is to recommend suitable
trainee teams based on project requirements, skills, roles,
experience, communication level, and availability.

Assign a generally generated team to a selected project.
"""

import json
import os
import math
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from typing import List
from sqlalchemy import create_engine, Column, Integer, String, text
from sqlalchemy.orm import sessionmaker, declarative_base, Session

app = FastAPI(title="TeamSync - Smart Trainee Team Matcher")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@db:5432/teamsync"
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

DBBase = declarative_base()

class TraineeDB(DBBase):
    __tablename__ = "trainees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    skills = Column(String, nullable=False)
    preferred_role = Column(String, nullable=False)
    communication_level = Column(Integer, nullable=False)

    domain_interest = Column(String, default="General")
    availability_status = Column(String, default="Available")
    current_project = Column(String, default="")
    experience_level = Column(String, default="Beginner")

class ProjectDB(DBBase):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String, nullable=False)
    domain = Column(String, nullable=False)
    required_skills = Column(String, nullable=False)
    required_roles = Column(String, nullable=False)
    team_size = Column(Integer, nullable=False)
    experience_required = Column(String, default="Beginner")
    project_status = Column(String, default="Open")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def skills_to_string(skills: List[str]) -> str:
    return ",".join(skill.strip() for skill in skills if skill.strip())


def string_to_skills(skills: str) -> List[str]:
    return [skill.strip() for skill in skills.split(",") if skill.strip()]

def trainee_to_dict(trainee: TraineeDB):
    return {
        "id": trainee.id,
        "name": trainee.name,
        "skills": string_to_skills(trainee.skills),
        "preferred_role": trainee.preferred_role,
        "communication_level": trainee.communication_level,
        "domain_interest": trainee.domain_interest or "General",
        "availability_status": trainee.availability_status or "Available",
        "current_project": trainee.current_project or "",
        "experience_level": trainee.experience_level or "Beginner"
    }

def project_to_dict(project: ProjectDB):
    return {
        "id": project.id,
        "project_name": project.project_name,
        "domain": project.domain,
        "required_skills": string_to_skills(project.required_skills),
        "required_roles": string_to_skills(project.required_roles),
        "team_size": project.team_size,
        "experience_required": project.experience_required or "Beginner",
        "project_status": project.project_status or "Open"
    }

def add_missing_columns():
    with engine.connect() as connection:
        connection.execute(text(
            "ALTER TABLE trainees ADD COLUMN IF NOT EXISTS domain_interest VARCHAR DEFAULT 'General'"
        ))
        connection.execute(text(
            "ALTER TABLE trainees ADD COLUMN IF NOT EXISTS availability_status VARCHAR DEFAULT 'Available'"
        ))
        connection.execute(text(
            "ALTER TABLE trainees ADD COLUMN IF NOT EXISTS current_project VARCHAR DEFAULT ''"
        ))
        connection.execute(text(
            "ALTER TABLE trainees ADD COLUMN IF NOT EXISTS experience_level VARCHAR DEFAULT 'Beginner'"
        ))

        connection.execute(text(
            "UPDATE trainees SET domain_interest = 'General' WHERE domain_interest IS NULL"
        ))
        connection.execute(text(
            "UPDATE trainees SET availability_status = 'Available' WHERE availability_status IS NULL"
        ))
        connection.execute(text(
            "UPDATE trainees SET current_project = '' WHERE current_project IS NULL"
        ))
        connection.execute(text(
            "UPDATE trainees SET experience_level = 'Beginner' WHERE experience_level IS NULL"
        ))

        connection.commit()

def seed_database():
    db = SessionLocal()

    existing_count = db.query(TraineeDB).count()

    if existing_count == 0:
        seed_data = load_trainees()

        for trainee in seed_data:
            db_trainee = TraineeDB(
                name=trainee["name"],
                skills=skills_to_string(trainee["skills"]),
                preferred_role=trainee["preferred_role"],
                communication_level=trainee["communication_level"]
            )

            db.add(db_trainee)

        db.commit()

    db.close()



@app.on_event("startup")
def startup_event():
    DBBase.metadata.create_all(bind=engine)
    add_missing_columns()
    seed_database()

class TraineeInput(BaseModel):
    name: str
    skills: List[str]
    preferred_role: str
    communication_level: int
    domain_interest: str = "General"
    availability_status: str = "Available"
    current_project: str = ""
    experience_level: str = "Beginner"

class ProjectInput(BaseModel):
    project_name: str
    domain: str
    required_skills: List[str]
    required_roles: List[str]
    team_size: int
    experience_required: str = "Beginner"
    project_status: str = "Open"

class CustomTeamAssignmentInput(BaseModel):
    project_id: int
    trainee_ids: List[int]

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "trainees.json")
SEED_FILE = os.path.join(BASE_DIR, "data", "trainees_seed.json")

sample_trainees = [
    {
        "id": 1,
        "name": "Vaibhav",
        "skills": ["Python", "SQL", "FastAPI"],
        "preferred_role": "Backend Developer",
        "communication_level": 8
    },
    {
        "id": 2,
        "name": "Aman",
        "skills": ["HTML", "CSS", "JavaScript"],
        "preferred_role": "Frontend Developer",
        "communication_level": 7
    },
    {
        "id": 3,
        "name": "Riya",
        "skills": ["Testing", "Documentation", "Communication"],
        "preferred_role": "Tester",
        "communication_level": 9
    },
    {
        "id": 4,
        "name": "Neha",
        "skills": ["UI Design", "Figma", "CSS"],
        "preferred_role": "UI Designer",
        "communication_level": 6
    },
    {
        "id": 5,
        "name": "Rahul",
        "skills": ["Java", "Spring Boot", "MySQL"],
        "preferred_role": "Backend Developer",
        "communication_level": 7
    },
    {
        "id": 6,
        "name": "Priya",
        "skills": ["React", "JavaScript", "API Integration"],
        "preferred_role": "Frontend Developer",
        "communication_level": 8
    },
    {
        "id": 7,
        "name": "Karan",
        "skills": ["Excel", "Analysis", "Presentation"],
        "preferred_role": "Business Analyst",
        "communication_level": 9
    },
    {
        "id": 8,
        "name": "Sneha",
        "skills": ["Python", "Machine Learning", "Data Analysis"],
        "preferred_role": "Data Analyst",
        "communication_level": 7
    }
]


def load_trainees():
    if os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0:
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            pass

    if os.path.exists(SEED_FILE) and os.path.getsize(SEED_FILE) > 0:
        with open(SEED_FILE, "r") as file:
            seed_data = json.load(file)

        with open(DATA_FILE, "w") as file:
            json.dump(seed_data, file, indent=4)

        return seed_data

    return sample_trainees


def save_trainees():
    with open(DATA_FILE, "w") as file:
        json.dump(trainees, file, indent=4)
trainees = load_trainees()


@app.get("/")
def home():
    return {
        "message": "TeamSync Backend is running successfully"
    }

@app.get("/db-test")
def db_test():
    try:
        connection = engine.connect()
        connection.close()

        return {
            "message": "Database connected successfully"
        }

    except Exception as error:
        return {
            "message": "Database connection failed",
            "error": str(error)
        }

@app.get("/db-trainees")
def get_db_trainees(db: Session = Depends(get_db)):
    trainees = db.query(TraineeDB).all()

    return {
        "total_trainees": len(trainees),
        "trainees": [trainee_to_dict(trainee) for trainee in trainees]
    }

@app.post("/add-trainee")
def add_trainee(trainee: TraineeInput, db: Session = Depends(get_db)):
    new_trainee = TraineeDB(
    name=trainee.name,
    skills=skills_to_string(trainee.skills),
    preferred_role=trainee.preferred_role,
    communication_level=trainee.communication_level,
    domain_interest=trainee.domain_interest,
    availability_status=trainee.availability_status,
    current_project=trainee.current_project,
    experience_level=trainee.experience_level
)

    db.add(new_trainee)
    db.commit()
    db.refresh(new_trainee)

    return {
        "message": "Trainee added successfully",
        "trainee": trainee_to_dict(new_trainee)
    }


@app.get("/trainees")
def get_trainees(db: Session = Depends(get_db)):
    trainees = db.query(TraineeDB).all()

    return {
        "total_trainees": len(trainees),
        "trainees": [trainee_to_dict(trainee) for trainee in trainees]
    }

@app.delete("/delete-trainee/{trainee_id}")
def delete_trainee(trainee_id: int, db: Session = Depends(get_db)):
    trainee = db.query(TraineeDB).filter(TraineeDB.id == trainee_id).first()

    if not trainee:
        return {
            "message": "Trainee not found"
        }

    db.delete(trainee)
    db.commit()

    return {
        "message": "Trainee deleted successfully"
    }

@app.put("/update-trainee/{trainee_id}")
def update_trainee(
    trainee_id: int,
    updated_trainee: TraineeInput,
    db: Session = Depends(get_db)
):
    trainee = db.query(TraineeDB).filter(TraineeDB.id == trainee_id).first()

    if not trainee:
        return {
            "message": "Trainee not found"
        }

    trainee.name = updated_trainee.name
    trainee.skills = skills_to_string(updated_trainee.skills)
    trainee.preferred_role = updated_trainee.preferred_role
    trainee.communication_level = updated_trainee.communication_level
    trainee.domain_interest = updated_trainee.domain_interest
    trainee.availability_status = updated_trainee.availability_status
    trainee.current_project = updated_trainee.current_project
    trainee.experience_level = updated_trainee.experience_level

    db.commit()
    db.refresh(trainee)

    return {
        "message": "Trainee updated successfully",
        "trainee": trainee_to_dict(trainee)
    }

def calculate_team_score(team):
    score = 0

    all_skills = []
    roles = []
    communication_scores = []

    for trainee in team:
        all_skills.extend(trainee["skills"])
        roles.append(trainee["preferred_role"])
        communication_scores.append(trainee["communication_level"])

    unique_skills = set(all_skills)
    unique_roles = set(roles)

    skill_score = min(len(unique_skills) * 5, 40)
    role_score = min(len(unique_roles) * 10, 30)

    if communication_scores:
        avg_communication = sum(communication_scores) / len(communication_scores)
        communication_score = min(avg_communication * 2, 20)
    else:
        communication_score = 0

    if len(team) >= 3:
        size_score = 10
    else:
        size_score = 5

    score = skill_score + role_score + communication_score + size_score

    return round(score, 2)

def get_team_reason(team):
    roles = list(set(member["preferred_role"] for member in team))

    all_skills = []

    for member in team:
        all_skills.extend(member["skills"])

    unique_skills = list(set(all_skills))

    return (
        f"This team is suggested because it has {len(unique_skills)} unique skills, "
        f"{len(roles)} different preferred roles, and a balanced communication profile."
    )

@app.post("/add-project")
def add_project(project: ProjectInput, db: Session = Depends(get_db)):
    new_project = ProjectDB(
        project_name=project.project_name,
        domain=project.domain,
        required_skills=skills_to_string(project.required_skills),
        required_roles=skills_to_string(project.required_roles),
        team_size=project.team_size,
        experience_required=project.experience_required,
        project_status=project.project_status
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return {
        "message": "Project added successfully",
        "project": project_to_dict(new_project)
    }


@app.get("/projects")
def get_projects(db: Session = Depends(get_db)):
    projects = db.query(ProjectDB).all()

    return {
        "total_projects": len(projects),
        "projects": [project_to_dict(project) for project in projects]
    }

@app.get("/generate-project-team/{project_id}")
def generate_project_team(project_id: int, db: Session = Depends(get_db)):

    """
    Generates a recommended trainee team for a selected project.

    The function checks:
    - Whether the project exists
    - Whether the project is open
    - Which trainees are currently available
    - Trainee match score based on project requirements
    - Required role coverage
    - Best matching trainees according to team size

    Returns the recommended team with match scores and reason.
    """

    project_record = db.query(ProjectDB).filter(ProjectDB.id == project_id).first()

    if not project_record:
        return {
            "message": "Project not found"
        }

    project = project_to_dict(project_record)

    if project["project_status"].lower() != "open":
        return {
            "message": "Project is not open for team generation"
        }

    db_trainees = db.query(TraineeDB).all()
    trainees = [trainee_to_dict(trainee) for trainee in db_trainees]

    available_trainees = []

    for trainee in trainees:
        if (
            trainee["availability_status"].lower() == "available"
            and trainee["current_project"] == ""
        ):
            available_trainees.append(trainee)

    scored_trainees = []

    for trainee in available_trainees:
        score, matched_skills = calculate_project_fit_score(trainee, project)

        scored_trainees.append({
            "trainee": trainee,
            "match_score": score,
            "matched_skills": matched_skills
        })

    scored_trainees = sorted(
        scored_trainees,
        key=lambda item: item["match_score"],
        reverse=True
    )

    selected_team = []
    covered_roles = set()

    required_roles = [
        role.lower() for role in project["required_roles"]
    ]

    # First priority: select trainees who cover required roles
    for item in scored_trainees:
        trainee = item["trainee"]
        role = trainee["preferred_role"].lower()

        if role in required_roles and role not in covered_roles:
            selected_team.append(item)
            covered_roles.add(role)

        if len(selected_team) == project["team_size"]:
            break

    # Second priority: fill remaining slots with best matching trainees
    for item in scored_trainees:
        if len(selected_team) == project["team_size"]:
            break

        if item not in selected_team:
            selected_team.append(item)

    average_score = 0

    if selected_team:
        total_score = sum(item["match_score"] for item in selected_team)
        average_score = round(total_score / len(selected_team), 2)

    return {
        "project": project,
        "available_trainees_checked": len(available_trainees),
        "recommended_team_size": len(selected_team),
        "team_match_score": average_score,
        "recommended_team": selected_team,
        "reason": "This team is recommended based on project skills, required roles, domain match, experience level, communication score, and trainee availability."
    }

@app.post("/assign-project-team/{project_id}")
def assign_project_team(project_id: int, db: Session = Depends(get_db)):

    """
    Assigns the recommended team to a project.

    After assignment:
    - Selected trainees are marked as Assigned
    - Their current_project field is updated
    - Project status is changed from Open to Assigned

    This prevents already assigned trainees from being recommended again.
    """
        
    project_record = db.query(ProjectDB).filter(ProjectDB.id == project_id).first()

    if not project_record:
        return {
            "message": "Project not found"
        }

    project = project_to_dict(project_record)

    if project["project_status"].lower() != "open":
        return {
            "message": "Project is not open for assignment"
        }

    team_response = generate_project_team(project_id, db)

    if "recommended_team" not in team_response or len(team_response["recommended_team"]) == 0:
        return {
            "message": "No suitable team found for this project"
        }

    assigned_members = []

    for item in team_response["recommended_team"]:
        trainee_id = item["trainee"]["id"]

        trainee_record = db.query(TraineeDB).filter(TraineeDB.id == trainee_id).first()

        if trainee_record:
            trainee_record.availability_status = "Assigned"
            trainee_record.current_project = project["project_name"]

            assigned_members.append(trainee_to_dict(trainee_record))

    project_record.project_status = "Assigned"

    db.commit()

    return {
        "message": "Team assigned successfully",
        "project_name": project["project_name"],
        "assigned_members": assigned_members
    }

def calculate_project_fit_score(trainee, project):
        
    """
    Calculates how suitable a trainee is for a specific project.

    The score is calculated using:
    - Skill match
    - Preferred role match
    - Domain interest match
    - Experience level match
    - Communication level

    Returns:
        score: Final matching score of the trainee.
        matched_skills: List of required skills matched by the trainee.
    """
        
    score = 0

    trainee_skills = [skill.lower() for skill in trainee["skills"]]
    required_skills = [skill.lower() for skill in project["required_skills"]]

    matched_skills = []

    for skill in required_skills:
        if skill in trainee_skills:
            matched_skills.append(skill)

    # Skill match - max 40
    if len(required_skills) > 0:
        skill_score = (len(matched_skills) / len(required_skills)) * 40
    else:
        skill_score = 0

    score += skill_score

    # Role match - max 25
    if trainee["preferred_role"].lower() in [
        role.lower() for role in project["required_roles"]
    ]:
        score += 25

    # Domain interest match - max 15
    if trainee["domain_interest"].lower() == project["domain"].lower():
        score += 15
    elif trainee["domain_interest"].lower() == "general":
        score += 5

    # Experience match - max 10
    if trainee["experience_level"].lower() == project["experience_required"].lower():
        score += 10

    # Communication score - max 10
    score += min(trainee["communication_level"], 10)

    return round(score, 2), matched_skills

@app.get("/generate-teams")
def generate_teams(team_size: int = 4, db: Session = Depends(get_db)):
    if team_size < 2:
        return {
            "message": "Team size must be at least 2"
        }

    db_trainees = db.query(TraineeDB).all()
    trainees = [trainee_to_dict(trainee) for trainee in db_trainees]

    if len(trainees) == 0:
        return {
            "total_trainees": 0,
            "recommended_teams": []
        }

    sorted_trainees = sorted(
        trainees,
        key=lambda trainee: trainee["communication_level"],
        reverse=True
    )

    number_of_teams = math.ceil(len(sorted_trainees) / team_size)

    teams = [[] for _ in range(number_of_teams)]

    for index, trainee in enumerate(sorted_trainees):
        team_index = index % number_of_teams
        teams[team_index].append(trainee)

    recommended_teams = []

    for index, team in enumerate(teams):
        team_score = calculate_team_score(team)

        recommended_teams.append({
            "team_name": f"Team {index + 1}",
            "members": team,
            "team_score": team_score,
            "reason": get_team_reason(team)
        })

    return {
        "total_trainees": len(trainees),
        "recommended_teams": recommended_teams
    }

@app.post("/assign-custom-team-to-project")
def assign_custom_team_to_project(
    assignment: CustomTeamAssignmentInput,
    db: Session = Depends(get_db)
):
    """
    Assigns a manually selected/generated team to a selected project.

    This is used when a general generated team is shown on the frontend
    and the user wants to assign that complete team to a specific project.
    """

    project_record = db.query(ProjectDB).filter(
        ProjectDB.id == assignment.project_id
    ).first()

    if not project_record:
        return {"message": "Project not found"}

    if project_record.project_status.lower() != "open":
        return {"message": "Project is already assigned or closed"}

    selected_trainees = db.query(TraineeDB).filter(
        TraineeDB.id.in_(assignment.trainee_ids)
    ).all()

    if len(selected_trainees) != len(assignment.trainee_ids):
        return {"message": "Some trainees were not found"}

    unavailable_trainees = []

    for trainee in selected_trainees:
        if (
            trainee.availability_status.lower() != "available"
            or trainee.current_project.strip() != ""
        ):
            unavailable_trainees.append(trainee.name)

    if unavailable_trainees:
        return {
            "message": "Some trainees are already assigned",
            "unavailable_trainees": unavailable_trainees
        }

    for trainee in selected_trainees:
        trainee.availability_status = "Assigned"
        trainee.current_project = project_record.project_name

    project_record.project_status = "Assigned"

    db.commit()

    return {
        "message": "Generated team assigned to project successfully",
        "project_name": project_record.project_name,
        "assigned_members": [trainee.name for trainee in selected_trainees]
    }