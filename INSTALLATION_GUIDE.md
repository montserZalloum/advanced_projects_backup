# Advanced Projects - Installation & Setup Guide

## 📋 Overview

Advanced Projects is a comprehensive PMI-PMP® aligned project management system for ERPNext that supports:
- **Agile** (Sprints, User Stories, Kanban, Burndown)
- **Waterfall** (Phases, Milestones, Gantt Charts)
- **Lean** (Value Streams, Waste Elimination)
- **Hybrid** (Combined Agile + Waterfall)

## 🚀 Installation Steps

### Step 1: App Installation

The app is already present in your `apps/` directory. Now you need to install it on your site.

```bash
# Navigate to bench directory
cd /home/zalloum/frappe-bench-env/frappe-bench

# Install the app on your site (replace with your actual site name)
bench --site [your-site-name] install-app advanced_projects

# Example:
# bench --site zain.conanacademy.com install-app advanced_projects
```

### Step 2: Run Migrations

After installation, run migrations to create all the doctypes in the database:

```bash
bench --site [your-site-name] migrate
```

### Step 3: Clear Cache & Build Assets

```bash
# Clear cache
bench --site [your-site-name] clear-cache

# Build assets (JavaScript and CSS)
bench build --app advanced_projects

# Or rebuild all
bench build
```

### Step 4: Restart Bench

```bash
# If running in development mode
bench restart

# If using supervisor (production)
sudo supervisorctl restart all
```

## 🎯 First Launch Setup

### Accessing Advanced Projects

1. Log into your ERPNext site
2. You should see **Advanced Projects** in the module list
3. Click on it to open the module

### Methodology Selection Wizard

On first launch, you'll see a welcome wizard:

1. **Select Methodologies**: Choose which project management methodologies you want to use
   - ✅ **Agile**: For iterative, sprint-based development
   - ✅ **Waterfall**: For sequential, phase-based projects
   - ✅ **Lean**: For waste elimination and continuous improvement
   - ✅ **Hybrid**: For combining Agile and Waterfall approaches

2. **Complete Setup**: Click "Complete Setup" to save your selection

3. The system will configure itself based on your chosen methodologies

## 📚 Usage Guide by Methodology

### 🔄 Agile Methodology

#### Creating an Agile Project

1. Go to **AP Project** > New
2. Fill in basic information:
   - Project Name
   - Project Code
   - **Methodology Type**: Select "Agile"
   - Project Manager
   - Start/End Dates
   - Budget

3. Add stakeholders, constraints, and success criteria

#### Setting Up Agile Workflow

1. **Create Product Backlog**:
   - Go to **AP Backlog** > New
   - Link to your project
   - Type: "Product Backlog"

2. **Add User Stories**:
   - Go to **AP User Story** > New
   - Write user story: "As a [user], I want [feature], so that [benefit]"
   - Add acceptance criteria
   - Assign story points
   - Link to backlog

3. **Create Sprints**:
   - Go to **AP Sprint** > New
   - Link to project
   - Set sprint duration (typically 2 weeks)
   - Define sprint goal
   - Set planned capacity (story points)

4. **Sprint Planning**:
   - Move user stories from Product Backlog to Sprint
   - Update sprint field in user stories

5. **Break Down into Tasks**:
   - Go to **AP Task** > New
   - Link to User Story (Parent Type: AP User Story)
   - Assign to team members
   - Estimate hours

6. **Track Progress**:
   - Use **AP Agile Board** for Kanban view
   - View **Burndown Chart** from sprint form
   - Monitor **Velocity Reports**

#### Agile Reports

- **Sprint Burndown**: Shows remaining work per day
- **Velocity Chart**: Average story points completed per sprint
- **Cumulative Flow**: Work items by status over time

### 🌊 Waterfall Methodology

#### Creating a Waterfall Project

1. Go to **AP Project** > New
2. Set **Methodology Type**: "Waterfall"
3. Define project scope, baseline, and budget

#### Setting Up Waterfall Workflow

1. **Create Phases**:
   - Go to **AP Phase** > New
   - Phase Types: Initiation, Planning, Execution, Testing, Deployment, Closure
   - Set sequence number
   - Define start/end dates
   - Set baseline dates
   - Define phase gate criteria

2. **Define Dependencies**:
   - Go to **AP Dependency** > New
   - Link predecessor and successor phases
   - Set dependency type (usually Finish-to-Start)

3. **Set Milestones**:
   - Go to **AP Milestone** > New
   - Link to phase
   - Set target date
   - Mark if critical path
   - Define deliverables

4. **Break Down Work (WBS)**:
   - Go to **AP WBS Element** > New
   - Create hierarchical structure
   - Use WBS codes (e.g., 1.0, 1.1, 1.1.1)
   - Define deliverables and acceptance criteria

5. **Create Tasks**:
   - Link tasks to WBS elements or phases
   - Set estimated hours and dates
   - Assign resources

#### Waterfall Reports

- **Gantt Chart**: Timeline view of phases and milestones
- **Milestone Tracker**: Status of all milestones
- **Baseline Variance**: Planned vs actual dates
- **Critical Path Analysis**

### 🎯 Lean Methodology

#### Creating a Lean Project

1. Go to **AP Project** > New
2. Set **Methodology Type**: "Lean"
3. Focus on value stream and waste elimination

#### Setting Up Lean Workflow

1. **Map Value Streams**:
   - Go to **AP Value Stream** > New
   - Define stream name
   - Identify start and end activities
   - Document the flow

2. **Define Activities**:
   - Go to **AP Lean Activity** > New
   - Link to value stream
   - Set sequence
   - **Activity Type**:
     - Value-Adding
     - Non-Value-Adding Necessary
     - Waste
   - Record cycle time and wait time

3. **Log Wastes**:
   - Go to **AP Waste Log** > New
   - **7 Types of Waste**:
     - Transport
     - Inventory
     - Motion
     - Waiting
     - Overproduction
     - Over-Processing
     - Defects
     - Unused Talent
   - Set impact level
   - Define elimination plan

4. **Analyze & Improve**:
   - Review waste analysis reports
   - Focus on high-impact wastes
   - Implement elimination plans
   - Track status

#### Lean Reports

- **Value Stream Map**: Visual flow with times
- **Waste Analysis**: Breakdown by type
- **Lead Time Trends**: Over time
- **Cycle Time Analysis**: By activity

### 🔀 Hybrid Methodology

Hybrid combines Waterfall phases with Agile sprints:

1. Create project with **Methodology Type**: "Hybrid"
2. Define **Waterfall Phases** at high level
3. Within execution phases, use **Agile Sprints**
4. Use Gantt for phase timeline
5. Use Kanban/Burndown for sprint execution

## 🛡️ PMI-PMP® Core Features

### Risk Management

1. **Create Risk Register**:
   - Go to **AP Risk Register** > New
   - Describe the risk
   - Set category, probability, impact
   - Risk score calculated automatically
   - Define mitigation strategy
   - Assign owner

2. **View Risk Matrix**:
   - From project form, click Reports > Risk Matrix
   - Visual probability vs impact grid

### Issue Management

1. **Log Issues**:
   - Go to **AP Issue Log** > New
   - Set priority and assign
   - Track resolution
   - Link to project

### Change Management

1. **Submit Change Requests**:
   - Go to **AP Change Request** > New
   - Describe change
   - Provide justification
   - Analyze impact on scope/schedule/cost
   - Workflow: Draft → Submitted → Under Review → Approved/Rejected

### Stakeholder Management

1. **Register Stakeholders**:
   - Go to **AP Stakeholder** > New
   - Link user/contact
   - Set interest and influence levels
   - Define engagement strategy
   - Set communication frequency

2. **Communication Plan**:
   - Go to **AP Communication Plan** > New
   - Define communication type and frequency
   - Set audience (stakeholders)
   - Assign responsible person

### Quality Management

1. **Create Quality Plan**:
   - Go to **AP Quality Plan** > New
   - Define quality objectives
   - Set quality standards
   - Define metrics (name, target, measurement method)
   - Set review frequency

### Resource Management

1. **Resource Planning**:
   - Go to **AP Resource Plan** > New
   - Add resources (Human/Equipment/Material)
   - Set allocated hours
   - Define cost rates
   - Set allocation periods

## 👥 Roles & Permissions

### Custom Roles Created

1. **AP Project Manager**: Full access to all features
2. **AP Team Member**: Can work on tasks, stories, log issues
3. **AP Stakeholder**: Read-only access to projects and reports
4. **AP Administrator**: Can configure settings

### Assigning Roles

1. Go to **User** doctype
2. Select a user
3. In "Roles" section, add desired AP roles
4. Save

## 📊 Dashboard & Reports

### Module Dashboard

The homepage shows:
- Total projects
- Active projects
- At-risk projects (high priority risks)
- Upcoming milestones (next 30 days)
- Quick actions
- Recent projects

### Available Reports

#### Project Overview
- Project health score
- Risk summary
- Issue summary
- Milestone status

#### Agile Reports
- Sprint Burndown Chart
- Velocity Report
- Cumulative Flow Diagram

#### Waterfall Reports
- Gantt Chart
- Milestone Tracker
- Baseline Variance

#### Lean Reports
- Waste Analysis
- Value Stream Map
- Lead/Cycle Time Analysis

#### Universal Reports
- Risk Matrix
- Change Log
- Resource Utilization
- Budget Variance

## 🔧 Configuration

### AP Settings

Access via: **AP Settings** (single doctype)

Options:
- **Enabled Methodologies**: Selected during wizard
- **Enable Baselines**: Track scope/schedule/cost baselines
- **Enable Earned Value Management**: EVM calculations
- **Auto Calculate Task Dates**: From dependencies
- **Notifications**: Milestone completion, risk changes

## 📖 Best Practices

### For Agile Projects
1. Keep sprints consistent (2 weeks recommended)
2. Groom backlog regularly
3. Use story points consistently
4. Hold sprint retrospectives
5. Track velocity over time

### For Waterfall Projects
1. Define clear phase gate criteria
2. Maintain detailed WBS
3. Track against baselines
4. Manage critical path carefully
5. Document phase transitions

### For Lean Projects
1. Map value streams early
2. Identify all 7 wastes
3. Prioritize high-impact wastes
4. Measure before and after improvements
5. Involve team in waste identification

### Universal Best Practices
1. **Regular Risk Reviews**: Weekly for high-risk projects
2. **Stakeholder Communication**: Per communication plan
3. **Change Control**: All scope changes via Change Request
4. **Quality Gates**: Don't skip quality checks
5. **Documentation**: Keep baselines and lessons learned

## 🐛 Troubleshooting

### Module Not Visible
```bash
bench --site [site-name] clear-cache
bench restart
```

### Permissions Issues
- Check user has appropriate AP roles
- Verify role permissions in Role Permission Manager

### Charts Not Loading
```bash
bench build --app advanced_projects
bench clear-cache
```

### Data Not Saving
- Check validation rules
- Look for error messages in browser console
- Check server logs: `bench --site [site-name] logs`

## 📞 Support

For issues or questions:
1. Check the error logs: `tail -f logs/frappe.log`
2. Review the architecture document: `ARCHITECTURE.md`
3. Contact your system administrator

## 🎓 Training Resources

### Recommended Learning Path

1. **Week 1**: PMI-PMP® Basics
   - Project lifecycle
   - Knowledge areas
   - Process groups

2. **Week 2**: Methodology Deep-Dive
   - Choose your primary methodology
   - Practice with sample project
   - Learn specific tools and reports

3. **Week 3**: Advanced Features
   - Risk management
   - Change control
   - Earned value management

4. **Week 4**: Team Rollout
   - Train team members
   - Define processes
   - Set up templates

## 🚦 Quick Start Checklist

- [ ] App installed on site
- [ ] Migrations run successfully
- [ ] Assets built and cache cleared
- [ ] Methodology wizard completed
- [ ] Custom roles assigned to users
- [ ] First project created
- [ ] Team trained on basics
- [ ] Communication plan established
- [ ] Risk register initiated
- [ ] Dashboard reviewed

## 🎉 You're Ready!

Your Advanced Projects module is now fully set up and ready to use. Start by creating your first project and exploring the features relevant to your chosen methodology.

Happy Project Managing! 🚀
