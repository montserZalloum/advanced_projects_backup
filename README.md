# Advanced Projects

**PMI-PMP® Aligned Project Management for ERPNext**

Advanced Projects is a comprehensive project management system built for ERPNext that implements industry-standard PMI-PMP® methodologies including Agile, Waterfall, Lean, and Hybrid approaches.

## ✨ Features

### 🎯 Multiple Methodologies
- **Agile**: Sprints, User Stories, Backlogs, Kanban boards, Burndown charts, Velocity tracking
- **Waterfall**: Sequential phases, Milestones, Gantt charts, Baseline tracking, Critical path
- **Lean**: Value stream mapping, Waste elimination (7 wastes), Lead/Cycle time analysis
- **Hybrid**: Combined Agile and Waterfall approaches for complex projects

### 📊 PMI-PMP® Standards
- Complete project lifecycle management (Initiating, Planning, Executing, Monitoring & Controlling, Closing)
- Work Breakdown Structure (WBS) support
- Risk Register with probability/impact matrix
- Issue Log with priority tracking
- Change Request management with approval workflow
- Stakeholder management with engagement strategies
- Communication planning
- Quality management with metrics
- Resource allocation and planning
- Baselines tracking (Scope, Schedule, Cost)

### 📈 Reports & Dashboards
- Project health scoring
- Sprint Burndown charts
- Velocity reports
- Gantt charts for timeline visualization
- Risk matrix visualization
- Waste analysis for Lean projects
- Earned Value Management (EVM) metrics
- Cumulative flow diagrams

### 🔐 Role-Based Access
- **AP Project Manager**: Full project management capabilities
- **AP Team Member**: Task execution and updates
- **AP Stakeholder**: Read-only project visibility
- **AP Administrator**: System configuration

## 📦 Installation

### Prerequisites
- ERPNext v14 or v15
- Frappe Framework
- Access to bench CLI

### Quick Install

```bash
# Navigate to your bench directory
cd /home/zalloum/frappe-bench-env/frappe-bench

# Install the app on your site
bench --site [your-site-name] install-app advanced_projects

# Run migrations
bench --site [your-site-name] migrate

# Build assets
bench build --app advanced_projects

# Restart
bench restart
```

## 🚀 Quick Start

1. **Access the Module**: After installation, find "Advanced Projects" in your ERPNext modules
2. **First Launch Wizard**: Select which methodologies you want to use (Agile, Waterfall, Lean, Hybrid)
3. **Create Your First Project**: Navigate to AP Project and create a new project
4. **Choose Your Workflow**: Based on your methodology, set up sprints, phases, or value streams

## 📚 Documentation

- **[Installation Guide](INSTALLATION_GUIDE.md)**: Detailed setup instructions and usage guide for each methodology
- **[Architecture](ARCHITECTURE.md)**: Complete data model and system design
- **[Commands Reference](COMMANDS.md)**: Quick command reference for common operations

## 🏗️ Architecture

### Core Doctypes
- **AP Project**: Central project entity
- **AP WBS Element**: Work breakdown structure (tree structure)
- **AP Risk Register**: Risk management
- **AP Issue Log**: Issue tracking
- **AP Change Request**: Change management with workflow
- **AP Stakeholder**: Stakeholder information and engagement
- **AP Communication Plan**: Project communications
- **AP Quality Plan**: Quality standards and metrics
- **AP Resource Plan**: Resource allocation

### Agile Doctypes
- **AP Sprint**: Sprint/iteration management
- **AP User Story**: User story tracking with story points
- **AP Task**: Granular task management
- **AP Backlog**: Product and sprint backlogs
- **AP Agile Board**: Kanban/Scrum board configuration

### Waterfall Doctypes
- **AP Phase**: Sequential project phases
- **AP Milestone**: Key project milestones
- **AP Dependency**: Task/phase dependencies

### Lean Doctypes
- **AP Value Stream**: Value stream mapping
- **AP Lean Activity**: Activities in value stream
- **AP Waste Log**: 7 wastes tracking and elimination

## 🎨 Screenshots

### Dashboard
The module homepage provides:
- Active project count and status
- At-risk project alerts
- Upcoming milestones
- Quick actions for common tasks
- Methodology-specific navigation

### Agile Features
- Sprint planning and tracking
- Burndown charts
- Velocity reports
- Kanban boards
- User story management

### Waterfall Features
- Gantt chart visualization
- Phase gate tracking
- Milestone management
- Baseline variance reports

### Lean Features
- Value stream mapping
- Waste identification by type
- Lead/cycle time tracking
- Continuous improvement tracking

## 🛠️ Development

### Setup Development Environment

```bash
cd apps/advanced_projects
pre-commit install
```

### Running Tests

```bash
bench --site [your-site-name] run-tests --app advanced_projects
```

### Building Assets

```bash
bench watch  # Development with hot reload
bench build --app advanced_projects  # Production build
```

## 🤝 Contributing

This app uses `pre-commit` for code formatting and linting. Please [install pre-commit](https://pre-commit.com/#installation) and enable it for this repository:

```bash
cd apps/advanced_projects
pre-commit install
```

Pre-commit is configured to use the following tools:
- ruff
- eslint
- prettier
- pyupgrade

## 📋 Roadmap

- [ ] Integration with ERPNext Timesheet
- [ ] Advanced EVM calculations
- [ ] Resource leveling algorithms
- [ ] AI-powered risk prediction
- [ ] Mobile app support
- [ ] Portfolio management
- [ ] Program management
- [ ] Integration with Git repositories
- [ ] Automated testing framework
- [ ] Custom workflow builder

## 🐛 Known Issues

None at this time. Please report issues through your system administrator.

## 📄 License

MIT License - See [license.txt](license.txt)

## 👥 Credits

**Developed by**: Corex  
**Email**: dev@corex.com

## 🆘 Support

For support and questions:
1. Review the [Installation Guide](INSTALLATION_GUIDE.md)
2. Check the [Commands Reference](COMMANDS.md)
3. Review the [Architecture Documentation](ARCHITECTURE.md)
4. Contact your system administrator

## 🎓 Training

For best results, we recommend:
1. Familiarize yourself with PMI-PMP® concepts
2. Choose one methodology to start with
3. Create a pilot project
4. Train team members progressively
5. Expand to other methodologies as needed

## 🌟 Why Advanced Projects?

- **Standards-Based**: Follows PMI-PMP® best practices
- **Flexible**: Support for multiple methodologies
- **Integrated**: Works seamlessly with ERPNext
- **Comprehensive**: All project management needs in one place
- **No Core Modifications**: Doesn't override ERPNext core modules
- **Extensible**: Easy to customize and extend

---

**Start managing your projects like a pro!** 🚀
