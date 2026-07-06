let allTrainees = [];
let allProjects = [];
let traineeListVisible = false;
let projectListVisible = false;

async function generateTeams() {
    const teamSize = document.getElementById("teamSize").value;
    const resultDiv = document.getElementById("result");

    resultDiv.innerHTML = "<p>Generating teams...</p>";

    try {
        const response = await fetch(`/api/generate-teams?team_size=${teamSize}`);

        if (!response.ok) {
            throw new Error("Backend response was not successful");
        }

        const data = await response.json();
        await loadProjectsForAssignment();

        resultDiv.innerHTML = "";

        if (!data.recommended_teams || data.recommended_teams.length === 0) {
            resultDiv.innerHTML = "<p>No teams generated.</p>";
            return;
        }

        data.recommended_teams.forEach((team, index) => {
            const teamCard = document.createElement("div");
            teamCard.className = "team-card";

            let membersHtml = "";

            team.members.forEach(member => {
                membersHtml += `
                    <div class="member">
                        <strong>${member.name}</strong><br>
                        Skills: ${member.skills.join(", ")}<br>
                        Preferred Role: ${member.preferred_role}<br>
                        Communication Level: ${member.communication_level}
                    </div>
                `;
            });

            const traineeIds = team.members.map(member => member.id).join(",");

let projectOptions = `<option value="">Select Project</option>`;

allProjects
    .filter(project => project.project_status === "Open")
    .forEach(project => {
        projectOptions += `
            <option value="${project.id}">
                ${project.project_name} - ${project.domain}
            </option>
        `;
    });

teamCard.innerHTML = `
    <h2>${team.team_name}</h2>
    <p class="score">Team Score: ${team.team_score}</p>
    <p>${team.reason}</p>
    <h3>Members</h3>
    ${membersHtml}

    <div class="assign-box">
        <h3>Assign This Team to Project</h3>

        <select id="projectSelect-${index}">
            ${projectOptions}
        </select>

        <button onclick="assignGeneratedTeamToProject('${traineeIds}', 'projectSelect-${index}')">
            Assign Team
        </button>
    </div>
`;

            resultDiv.appendChild(teamCard);
        });

    } catch (error) {
        resultDiv.innerHTML = "<p>Error connecting to backend. Please check if backend is running.</p>";
        console.error(error);
    }
}

async function addTrainee() {
    const name = document.getElementById("name").value;
    const skills = document.getElementById("skills").value
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill !== "");

    const role = document.getElementById("role").value;
    const communication = parseInt(document.getElementById("communication").value);
    const domainInterest = document.getElementById("domainInterest").value.trim() || "General";
const availabilityStatus = document.getElementById("availabilityStatus").value.trim();
const currentProject = document.getElementById("currentProject").value.trim();
const experienceLevel = document.getElementById("experienceLevel").value.trim() || "Beginner";

if (availabilityStatus.toLowerCase() === "assigned" && currentProject === "") {
    alert("Please enter current project name for assigned trainee.");
    return;
}

    if (!name || skills.length === 0 || !role || !communication) {
        alert("Please fill all trainee details.");
        return;
    }

    if (communication < 1 || communication > 10) {
        alert("Communication level must be between 1 and 10.");
        return;
    }

    const traineeData = {
    name: name,
    skills: skills,
    preferred_role: role,
    communication_level: communication,
    domain_interest: domainInterest,
    availability_status: availabilityStatus,
    current_project: availabilityStatus.toLowerCase() === "available" ? "" : currentProject,
    experience_level: experienceLevel
};

    try {
        const response = await fetch("/api/add-trainee", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(traineeData)
        });

        const data = await response.json();

        alert(data.message);
        getTrainees();

        document.getElementById("name").value = "";
        document.getElementById("skills").value = "";
        document.getElementById("role").value = "";
        document.getElementById("communication").value = "";
        document.getElementById("domainInterest").value = "";
        document.getElementById("availabilityStatus").value = "Available";
        document.getElementById("currentProject").value = "";
        document.getElementById("experienceLevel").value = "";

    } catch (error) {
        alert("Error adding trainee. Please check backend.");
        console.error(error);
    }
}

async function getTrainees() {
    const traineeListDiv = document.getElementById("traineeList");

    traineeListDiv.innerHTML = "<p>Loading trainees...</p>";

    try {
        const response = await fetch("/api/trainees");

        if (!response.ok) {
            throw new Error("Unable to fetch trainees");
        }

        const data = await response.json();

        allTrainees = data.trainees;

        updateDashboard();
populateRoleFilter();

document.getElementById("searchInput").value = "";
document.getElementById("roleFilter").value = "";

renderTrainees();

    } catch (error) {
        traineeListDiv.innerHTML = "<p>Error loading trainees.</p>";
        console.error(error);
    }
}

async function toggleTrainees() {
    const traineeListDiv = document.getElementById("traineeList");
    const toggleBtn = document.getElementById("toggleTraineesBtn");

    if (traineeListVisible) {
        traineeListDiv.innerHTML = "";
        traineeListDiv.style.display = "none";

        document.getElementById("searchInput").value = "";
        document.getElementById("roleFilter").value = "";

        toggleBtn.innerText = "View Trainees";
        traineeListVisible = false;
    } else {
        traineeListDiv.style.display = "block";

        await getTrainees();

        toggleBtn.innerText = "Hide Trainees";
        traineeListVisible = true;
    }
}

function updateDashboard() {
    const totalTrainees = allTrainees.length;

    const uniqueRoles = new Set(
        allTrainees.map(trainee => trainee.preferred_role)
    );

    const totalCommunication = allTrainees.reduce(
        (sum, trainee) => sum + trainee.communication_level,
        0
    );

    const averageCommunication = totalTrainees > 0
        ? (totalCommunication / totalTrainees).toFixed(1)
        : 0;

    document.getElementById("totalTrainees").innerText = totalTrainees;
    document.getElementById("totalRoles").innerText = uniqueRoles.size;
    document.getElementById("avgCommunication").innerText = averageCommunication;
}


function populateRoleFilter() {
    const roleFilter = document.getElementById("roleFilter");

    const uniqueRoles = [...new Set(
        allTrainees.map(trainee => trainee.preferred_role)
    )];

    roleFilter.innerHTML = `<option value="">All Roles</option>`;

    uniqueRoles.forEach(role => {
        roleFilter.innerHTML += `
            <option value="${role}">${role}</option>
        `;
    });

    roleFilter.value = "";
}


function renderTrainees() {
    const traineeListDiv = document.getElementById("traineeList");
    const searchValue = document.getElementById("searchInput").value.toLowerCase();
    const selectedRole = document.getElementById("roleFilter").value;

    let filteredTrainees = allTrainees.filter(trainee => {
        const nameMatch = trainee.name.toLowerCase().includes(searchValue);

        const skillMatch = trainee.skills.some(skill =>
            skill.toLowerCase().includes(searchValue)
        );

        const roleMatch = selectedRole === "" || trainee.preferred_role === selectedRole;

        return (nameMatch || skillMatch) && roleMatch;
    });

    traineeListDiv.innerHTML = `
        <p><strong>Showing:</strong> ${filteredTrainees.length} trainees</p>
    `;

    if (filteredTrainees.length === 0) {
        traineeListDiv.innerHTML += "<p>No matching trainees found.</p>";
        return;
    }

    filteredTrainees.forEach(trainee => {
        const traineeCard = document.createElement("div");
        traineeCard.className = "member";

        const statusClass = trainee.availability_status === "Assigned"
    ? "status-assigned"
    : "status-available";

traineeCard.innerHTML = `
    <strong>${trainee.name}</strong><br>
    Skills: ${trainee.skills.join(", ")}<br>
    Preferred Role: ${trainee.preferred_role}<br>
    Domain Interest: ${trainee.domain_interest || "General"}<br>
    Experience Level: ${trainee.experience_level || "Beginner"}<br>
    Communication Level: ${trainee.communication_level}<br>
    Current Project: ${trainee.current_project || "None"}<br><br>

    <span class="status-badge ${statusClass}">
        ${trainee.availability_status || "Available"}
    </span>
    <br><br>

    <button onclick="deleteTrainee(${trainee.id})">Delete</button>
    <button onclick="fillEditForm(${trainee.id})">Edit</button>
`;

        traineeListDiv.appendChild(traineeCard);
    });
}

async function deleteTrainee(id) {
    const confirmDelete = confirm("Are you sure you want to delete this trainee?");

    if (!confirmDelete) {
        return;
    }

    try {
        const response = await fetch(`/api/delete-trainee/${id}`, {
            method: "DELETE"
        });

        const data = await response.json();

        alert(data.message);
        getTrainees();

    } catch (error) {
        alert("Error deleting trainee.");
        console.error(error);
    }
}

function fillEditForm(id) {
    const trainee = allTrainees.find(item => item.id === id);

    if (!trainee) {
        alert("Trainee not found.");
        return;
    }

    document.getElementById("editId").value = trainee.id;
    document.getElementById("editName").value = trainee.name;
    document.getElementById("editSkills").value = trainee.skills.join(", ");
    document.getElementById("editRole").value = trainee.preferred_role;
    document.getElementById("editCommunication").value = trainee.communication_level;
    document.getElementById("editDomainInterest").value = trainee.domain_interest || "General";
document.getElementById("editAvailabilityStatus").value = trainee.availability_status || "Available";
document.getElementById("editCurrentProject").value = trainee.current_project || "";
document.getElementById("editExperienceLevel").value = trainee.experience_level || "Beginner";

    document.getElementById("editBox").style.display = "block";
}

async function updateTrainee() {
    const id = document.getElementById("editId").value;
    const name = document.getElementById("editName").value;
    const skills = document.getElementById("editSkills").value
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill !== "");

    const role = document.getElementById("editRole").value;
    const communication = parseInt(document.getElementById("editCommunication").value);
    const domainInterest = document.getElementById("editDomainInterest").value || "General";
const availabilityStatus = document.getElementById("editAvailabilityStatus").value || "Available";
const currentProject = document.getElementById("editCurrentProject").value || "";
const experienceLevel = document.getElementById("editExperienceLevel").value || "Beginner";
if (availabilityStatus === "Assigned" && currentProject.trim() === "") {
    alert("Please enter current project name for assigned trainee.");
    return;
}

    if (!name || skills.length === 0 || !role || !communication) {
        alert("Please fill all details.");
        return;
    }

    if (communication < 1 || communication > 10) {
        alert("Communication level must be between 1 and 10.");
        return;
    }

    const traineeData = {
    name: name,
    skills: skills,
    preferred_role: role,
    communication_level: communication,
    domain_interest: domainInterest,
    availability_status: availabilityStatus,
    current_project: availabilityStatus === "Available" ? "" : currentProject,
    experience_level: experienceLevel
};

    try {
        const response = await fetch(`/api/update-trainee/${id}`, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(traineeData)
        });

        const data = await response.json();

        alert(data.message);

        document.getElementById("editBox").style.display = "none";
        getTrainees();

    } catch (error) {
        alert("Error updating trainee.");
        console.error(error);
    }
}

async function addProject() {
    const projectName = document.getElementById("projectName").value;
    const domain = document.getElementById("projectDomain").value;

    const requiredSkills = document.getElementById("requiredSkills").value
        .split(",")
        .map(skill => skill.trim())
        .filter(skill => skill !== "");

    const requiredRoles = document.getElementById("requiredRoles").value
        .split(",")
        .map(role => role.trim())
        .filter(role => role !== "");

    const teamSize = parseInt(document.getElementById("projectTeamSize").value);
    if (teamSize < 2) {
    alert("Project team size must be at least 2.");
    return;
}
    const experienceRequired = document.getElementById("experienceRequired").value.trim() || "Beginner";

    if (!projectName || !domain || requiredSkills.length === 0 || requiredRoles.length === 0 || !teamSize) {
        alert("Please fill all project details.");
        return;
    }

    const projectData = {
        project_name: projectName,
        domain: domain,
        required_skills: requiredSkills,
        required_roles: requiredRoles,
        team_size: teamSize,
        experience_required: experienceRequired,
        project_status: "Open"
    };

    try {
        const response = await fetch("/api/add-project", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(projectData)
        });

        const data = await response.json();

        alert(data.message);

        document.getElementById("projectName").value = "";
        document.getElementById("projectDomain").value = "";
        document.getElementById("requiredSkills").value = "";
        document.getElementById("requiredRoles").value = "";
        document.getElementById("projectTeamSize").value = "";
        document.getElementById("experienceRequired").value = "";

        getProjects();
        document.getElementById("projectList").style.display = "block";
document.getElementById("toggleProjectsBtn").innerText = "Hide Projects";
projectListVisible = true;

    } catch (error) {
        alert("Error adding project.");
        console.error(error);
    }
}

async function toggleProjects() {
    const projectListDiv = document.getElementById("projectList");
    const toggleBtn = document.getElementById("toggleProjectsBtn");

    if (projectListVisible) {
        projectListDiv.innerHTML = "";
        projectListDiv.style.display = "none";

        toggleBtn.innerText = "View Projects";
        projectListVisible = false;
    } else {
        projectListDiv.style.display = "block";

        await getProjects();

        toggleBtn.innerText = "Hide Projects";
        projectListVisible = true;
    }
}

async function getProjects() {
    const projectListDiv = document.getElementById("projectList");

    projectListDiv.innerHTML = "<p>Loading projects...</p>";

    try {
        const response = await fetch("/api/projects");

        if (!response.ok) {
            throw new Error("Unable to fetch projects");
        }

        const data = await response.json();

        allProjects = data.projects;

        projectListDiv.innerHTML = `
            <p><strong>Total Projects:</strong> ${data.total_projects}</p>
        `;

        if (data.projects.length === 0) {
            projectListDiv.innerHTML += "<p>No projects added yet.</p>";
            return;
        }

        data.projects.forEach(project => {
            const projectCard = document.createElement("div");
            projectCard.className = "member";

            projectCard.innerHTML = `
                <strong>${project.project_name}</strong><br>
                Domain: ${project.domain}<br>
                Required Skills: ${project.required_skills.join(", ")}<br>
                Required Roles: ${project.required_roles.join(", ")}<br>
                Team Size: ${project.team_size}<br>
                Experience Required: ${project.experience_required}<br>
                Status: ${project.project_status}<br><br>

                <button onclick="generateProjectTeam(${project.id})">Generate Team</button>
                <button onclick="assignProjectTeam(${project.id})">Assign Team</button>
            `;

            projectListDiv.appendChild(projectCard);
        });

    } catch (error) {
        projectListDiv.innerHTML = "<p>Error loading projects.</p>";
        console.error(error);
    }
}

async function generateProjectTeam(projectId) {
    const resultDiv = document.getElementById("result");

    resultDiv.innerHTML = "<p>Generating project-based team...</p>";

    try {
        const response = await fetch(`/api/generate-project-team/${projectId}`);

        if (!response.ok) {
            throw new Error("Unable to generate project team");
        }

        const data = await response.json();

        if (!data.recommended_team || data.recommended_team.length === 0) {
            resultDiv.innerHTML = `<p>${data.message || "No suitable team found."}</p>`;
            return;
        }

        let teamHtml = `
            <div class="team-card">
                <h2>Recommended Team for ${data.project.project_name}</h2>
                <p><strong>Project Domain:</strong> ${data.project.domain}</p>
                <p><strong>Required Skills:</strong> ${data.project.required_skills.join(", ")}</p>
                <p><strong>Required Roles:</strong> ${data.project.required_roles.join(", ")}</p>
                <p><strong>Team Match Score:</strong> <span class="score">${data.team_match_score}</span></p>
                <p>${data.reason}</p>

                <h3>Recommended Members</h3>
        `;

        data.recommended_team.forEach(item => {
            const trainee = item.trainee;

            teamHtml += `
                <div class="member">
                    <strong>${trainee.name}</strong><br>
                    Role: ${trainee.preferred_role}<br>
                    Skills: ${trainee.skills.join(", ")}<br>
                    Domain Interest: ${trainee.domain_interest || "General"}<br>
                    Experience Level: ${trainee.experience_level || "Beginner"}<br>
                    Communication Level: ${trainee.communication_level}<br>
                    Matched Skills: ${item.matched_skills.length > 0 ? item.matched_skills.join(", ") : "No direct skill match"}<br>
                    Match Score: ${item.match_score}<br>
                    Availability: ${trainee.availability_status || "Available"}<br>
                    Current Project: ${trainee.current_project || "None"}
                </div>
            `;
        });

        teamHtml += `
            <br>
            <button onclick="assignProjectTeam(${projectId})">
                Assign This Team to Project
            </button>
        `;

        teamHtml += `</div>`;

        resultDiv.innerHTML = teamHtml;

    } catch (error) {
        resultDiv.innerHTML = "<p>Error generating project team.</p>";
        console.error(error);
    }
}


async function assignProjectTeam(projectId) {
    const confirmAssign = confirm("Are you sure you want to assign this recommended team to the project?");

    if (!confirmAssign) {
        return;
    }

    try {
        const response = await fetch(`/api/assign-project-team/${projectId}`, {
            method: "POST"
        });

        const data = await response.json();

        alert(data.message);

        getProjects();
        getTrainees();

    } catch (error) {
        alert("Error assigning project team.");
        console.error(error);
    }
}

async function loadProjectsForAssignment() {
    try {
        const response = await fetch("/api/projects");

        if (!response.ok) {
            throw new Error("Unable to load projects");
        }

        const data = await response.json();
        allProjects = data.projects || [];

    } catch (error) {
        console.error("Error loading projects for assignment:", error);
        allProjects = [];
    }
}

async function assignGeneratedTeamToProject(traineeIdsText, selectId) {
    const projectId = document.getElementById(selectId).value;

    if (!projectId) {
        alert("Please select a project first.");
        return;
    }

    const confirmAssign = confirm("Are you sure you want to assign this whole team to the selected project?");

    if (!confirmAssign) {
        return;
    }

    const traineeIds = traineeIdsText
        .split(",")
        .map(id => parseInt(id));

    try {
        const response = await fetch("/api/assign-custom-team-to-project", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                project_id: parseInt(projectId),
                trainee_ids: traineeIds
            })
        });

        const data = await response.json();

        alert(data.message);

        getTrainees();
        getProjects();

    } catch (error) {
        alert("Error assigning generated team to project.");
        console.error(error);
    }
}