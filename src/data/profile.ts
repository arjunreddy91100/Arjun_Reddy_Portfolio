// Experience and skills shown on the homepage and /about.
// Everything here comes from the resume in public/assets. Keep the two in step:
// if a line isn't true on the resume, it shouldn't be here either.

export interface Role {
  title: string;
  company: string;
  location: string;
  start: string;
  end: string;
  /** One line for the compact homepage timeline. */
  summary: string;
  /** Shown on /about. */
  highlights: string[];
  tags: string[];
}

export const EXPERIENCE: Role[] = [
  {
    title: 'Software Developer',
    company: 'Rs Technologies Inc',
    location: 'Novi, MI',
    start: 'Jan 2026',
    end: 'Present',
    summary:
      'Full-stack work on an enterprise HR management system, from Angular screens through REST APIs to SQL Server and Azure data pipelines.',
    highlights: [
      'Built REST APIs to create, update, list and search employee profiles, and designed the SQL Server schemas and persistence layer behind them, including reporting-manager hierarchies.',
      'Secured the system with JWT authentication, role-based access for Admin, HR and Employee users, and audit logging of who viewed or changed employee data.',
      "Connected the product's data to Azure Data Factory and Databricks pipelines feeding Azure Synapse, SSRS and Power BI reporting.",
      'Tuned queries for employee search and reporting views, and traced API latency and failures with Azure Application Insights.',
    ],
    tags: ['C#/.NET', 'Angular', 'SQL Server', 'Azure Data Factory', 'Databricks', 'JWT'],
  },
  {
    title: 'Software Developer',
    company: 'Tech Talent Connect LLC',
    location: 'Remote, USA',
    start: 'Apr 2025',
    end: 'Jan 2026',
    summary: 'Python and Flask backend services and REST APIs, with the MySQL and PostgreSQL data models behind them.',
    highlights: [
      'Built and maintained Python/Flask backend services and REST APIs for core features and third-party integrations.',
      'Designed schemas and wrote queries in MySQL and PostgreSQL to support those APIs, reviewing data changes alongside code changes.',
      'Diagnosed production defects from logs and backend debugging, and documented APIs and deployment workflows for the team.',
    ],
    tags: ['Python', 'Flask', 'PostgreSQL', 'MySQL', 'REST APIs'],
  },
  {
    title: 'Software Developer',
    company: 'AirFi.in',
    location: 'Hyderabad, India',
    start: 'Jan 2021',
    end: 'Jun 2023',
    summary: 'Web features on top of Python APIs, reporting SQL, and Python scripts that automated data cleanup.',
    highlights: [
      'Built responsive web features in JavaScript, HTML and CSS, wired to Python backend API endpoints.',
      'Designed relational schemas and wrote SQL for reporting, changing the schema alongside each feature.',
      'Automated internal data-processing workflows with Python scripts, cutting manual data cleanup.',
    ],
    tags: ['Python', 'SQL', 'JavaScript', 'HTML / CSS'],
  },
];

export interface SkillGroup {
  name: string;
  items: string[];
}

// Only skills that show up in the experience above or in a project write-up.
export const SKILLS: SkillGroup[] = [
  { name: 'Languages', items: ['Python', 'SQL', 'C#', 'JavaScript', 'HTML / CSS'] },
  {
    name: 'Data & cloud',
    items: ['SQL Server', 'PostgreSQL', 'MySQL', 'SQLite', 'Azure Data Factory', 'Databricks', 'Azure Synapse', 'AWS'],
  },
  { name: 'Backend', items: ['REST API design', 'Flask', 'FastAPI', '.NET', 'JWT auth', 'Role-based access', 'Postman'] },
  { name: 'AI & LLMs', items: ['Ollama (local LLMs)', 'OpenAI API', 'Text-to-SQL', 'Prompt engineering', 'n8n'] },
  { name: 'Front end & testing', items: ['Angular', 'Playwright', 'Application Insights', 'Git', 'Agile / Scrum'] },
];

export const EDUCATION = {
  degree: 'M.S., Information Technology',
  school: 'University of Wisconsin–Milwaukee',
  date: 'Dec 2024',
  coursework: ['Machine Learning', 'Artificial Intelligence', 'Business Intelligence', 'Big Data in Business'],
};
