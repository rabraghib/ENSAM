const projects = [
  {
    name: 'Project 1',
    dateDebut: '2023-01-01',
    dateFin: '2023-06-01',
    progress: 50,
  },
  {
    name: 'Project 2',
    dateDebut: '2023-02-15',
    dateFin: '2023-07-30',
    progress: 75,
  },
  {
    name: 'Project 3',
    dateDebut: '2023-03-10',
    dateFin: '2023-09-15',
    progress: 30,
  },
  {
    name: 'Project 4',
    dateDebut: '2023-04-05',
    dateFin: '2023-08-20',
    progress: 90,
  },
  {
    name: 'Project 5',
    dateDebut: '2023-05-20',
    dateFin: '2024-01-10',
    progress: 10,
  },
  {
    name: 'Project 6',
    dateDebut: '2023-06-15',
    dateFin: '2023-12-25',
    progress: 60,
  },
];

const priorities = [
  {
    name: 'Élevé',
    color: 'red',
    tooltipText: 'Traiter en priorité',
  },
  {
    name: 'Moyen',
    color: 'amber',
    tooltipText: 'Traiter après les tâches urgentes',
  },
  {
    name: 'Faible',
    color: 'green',
    tooltipText: 'Peut être traitée plus tard',
  },
];
const statuses = [
  { name: 'À faire', color: 'amber' },
  { name: 'En cours', color: 'indigo' },
  { name: 'Terminé', color: 'green' },
];

const tasks = Array.from({ length: 20 }, (_, i) => {
  const dateLimitDay = Math.floor(Math.random() * 30) + 1;
  const dateLimitMonth = Math.floor(Math.random() * 12) + 1;
  return {
    name: `Tâche ${i + 1}`,
    dateLimit: `${dateLimitDay}-${dateLimitMonth}-2025`,
    status: statuses[Math.floor(Math.random() * statuses.length)],
    priority: priorities[Math.floor(Math.random() * priorities.length)],
  };
});

function generateProjectsGraph() {
  return {
    labels: projects.map((project) => project.name),
    data: projects.map((project) => project.progress),
  };
}

function generateProjectRow(project) {
  return `<tr>
    <td>${project.name}</td>
    <td>${project.dateDebut}</td>
    <td>${project.dateFin}</td>
    <td class="progress">
      <span>${project.progress}%</span>
      <div class="progress-bar"><div style="width: ${project.progress}%;"></div></div>
    </td>
  </tr>`;
}

function generateTaskRow(task) {
  return `<tr draggable="true" class="cursor-move">
    <td>${task.name}</td>
    <td>
      <span class="relative group">
        <span class="badge badge-${task.priority.color}">${task.priority.name}</span>
        <span class="tooltip">${task.priority.tooltipText}</span>
      </span>
    </td>
    <td>17-04-2025</td>
    <td>
      <span class="badge badge-${task.status.color}">${task.status.name}</span>
    </td>
    <td>
      <button class="delete-button mr-1">
        <img src="./src/edit.svg" class="size-4" />
      </button>
      <button class="edit-button">
        <img src="./src/delete.svg" class="size-4" />
      </button>
    </td>
  </tr>`;
}

console.log(tasks.map((project) => generateTaskRow(project)).join(''));
