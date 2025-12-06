# Advanced Projects - Architecture & Data Model

## Overview
This document outlines the complete architecture for the Advanced Projects system, implementing PMI-PMP® standards with support for Agile, Waterfall, Lean, and Hybrid methodologies.

## Module Structure
```
advanced_projects/
├── advanced_projects/
│   ├── advanced_projects/           # Module folder
│   │   └── doctype/                 # All doctypes
│   ├── config/
│   │   └── desktop.py              # Module configuration
│   ├── public/
│   │   ├── js/                     # Client-side scripts
│   │   └── css/                    # Styles
│   ├── templates/
│   ├── www/                        # Web pages
│   │   └── advanced-projects/      # Module homepage
│   └── hooks.py
```

## Core Data Model (PMI-PMP® Foundation)

### 1. AP Settings (Singleton)
**Purpose**: Global configuration and methodology selection
- `enabled_methodologies` (MultiSelect): Agile, Waterfall, Lean, Hybrid
- `default_project_template` (Link)
- `enable_baselines` (Check)
- `setup_completed` (Check)

### 2. AP Project
**Purpose**: Central project entity following PMI-PMP® lifecycle
- Basic Info: project_name, project_code, description
- **Methodology**: methodology_type (Select: Agile, Waterfall, Lean, Hybrid)
- **Lifecycle**: project_phase (Select: Initiating, Planning, Executing, Monitoring & Controlling, Closing)
- **Stakeholders**: sponsor (Link: User), project_manager (Link: User/Employee)
- **Dates & Budget**: start_date, end_date, planned_budget, actual_cost
- **Baselines**: scope_baseline, schedule_baseline, cost_baseline (JSON/Text)
- **Status**: status (Select: Planning, Active, On Hold, Completed, Cancelled)
- **Relations**: 
  - Child Table: stakeholders (AP Project Stakeholder)
  - Child Table: constraints
  - Child Table: assumptions
  - Child Table: success_criteria

### 3. AP WBS Element
**Purpose**: Work Breakdown Structure for decomposing work
- `project` (Link: AP Project)
- `parent_wbs_element` (Link: AP WBS Element) - for hierarchy
- `wbs_code` (Data)
- `title` (Data)
- `description` (Text Editor)
- `deliverables` (Text)
- `acceptance_criteria` (Text)
- `level` (Int) - depth in hierarchy
- `is_group` (Check)
- Tree structure enabled

### 4. AP Risk Register
**Purpose**: Track and manage project risks
- `project` (Link: AP Project)
- `risk_id` (Data)
- `risk_description` (Text)
- `category` (Select: Technical, External, Organizational, Project Management)
- `probability` (Select: Very Low, Low, Medium, High, Very High)
- `impact` (Select: Very Low, Low, Medium, High, Very High)
- `risk_score` (Int) - calculated
- `mitigation_strategy` (Text)
- `owner` (Link: User)
- `status` (Select: Identified, Assessed, Mitigated, Closed)

### 5. AP Issue Log
**Purpose**: Track project issues
- `project` (Link: AP Project)
- `issue_id` (Data)
- `title` (Data)
- `description` (Text Editor)
- `priority` (Select: Low, Medium, High, Critical)
- `raised_by` (Link: User)
- `assigned_to` (Link: User)
- `date_raised` (Date)
- `target_resolution_date` (Date)
- `status` (Select: Open, In Progress, Resolved, Closed)
- `resolution_notes` (Text)

### 6. AP Change Request
**Purpose**: Manage project changes with approval workflow
- `project` (Link: AP Project)
- `change_id` (Data)
- `title` (Data)
- `description` (Text Editor)
- `requested_by` (Link: User)
- `request_date` (Date)
- `change_type` (Select: Scope, Schedule, Cost, Quality, Other)
- `impact_analysis` (Text) - on triple constraint
- `justification` (Text)
- `status` (Select: Draft, Submitted, Under Review, Approved, Rejected, Implemented)
- Workflow: Draft → Submitted → Under Review → Approved/Rejected → Implemented

### 7. AP Stakeholder
**Purpose**: Manage stakeholder information
- `project` (Link: AP Project)
- `stakeholder_name` (Link: User/Contact)
- `role` (Data)
- `interest_level` (Select: Low, Medium, High)
- `influence_level` (Select: Low, Medium, High)
- `engagement_strategy` (Text)
- `contact_frequency` (Select: Daily, Weekly, Bi-weekly, Monthly)

### 8. AP Communication Plan
**Purpose**: Define project communications
- `project` (Link: AP Project)
- `communication_type` (Select: Status Report, Meeting, Email Update, Dashboard)
- `frequency` (Select: Daily, Weekly, Bi-weekly, Monthly, Quarterly)
- `audience` (Table: MultiSelect stakeholders)
- `responsible_person` (Link: User)
- `delivery_method` (Select: Email, Meeting, Report, Dashboard)

### 9. AP Quality Plan
**Purpose**: Define quality standards and metrics
- `project` (Link: AP Project)
- `quality_objective` (Data)
- `quality_metrics` (Table: metric_name, target_value, measurement_method)
- `quality_standards` (Text)
- `review_frequency` (Select)
- `responsible_person` (Link: User)

### 10. AP Resource Plan
**Purpose**: Resource allocation and planning
- `project` (Link: AP Project)
- Child Table: resources
  - `resource_type` (Select: Human, Equipment, Material)
  - `resource_name` (Link: User/Item)
  - `allocated_hours` (Float)
  - `cost_rate` (Currency)
  - `allocation_start` (Date)
  - `allocation_end` (Date)

## Agile Methodology Doctypes

### 11. AP Backlog
**Purpose**: Product/Sprint backlog management
- `project` (Link: AP Project)
- `backlog_name` (Data)
- `backlog_type` (Select: Product Backlog, Sprint Backlog)
- `description` (Text)
- `status` (Select: Active, Archived)

### 12. AP Sprint
**Purpose**: Agile sprint/iteration
- `project` (Link: AP Project)
- `sprint_name` (Data)
- `sprint_number` (Int)
- `start_date` (Date)
- `end_date` (Date)
- `sprint_goal` (Text)
- `planned_capacity` (Int) - story points
- `actual_velocity` (Int) - calculated
- `status` (Select: Planning, Active, Completed, Cancelled)
- `retrospective_notes` (Text)

### 13. AP User Story
**Purpose**: Agile user story
- `project` (Link: AP Project)
- `backlog` (Link: AP Backlog)
- `sprint` (Link: AP Sprint) - optional
- `story_id` (Data)
- `title` (Data)
- `user_story` (Text) - As a... I want... So that...
- `acceptance_criteria` (Text)
- `story_points` (Int)
- `priority` (Select: Low, Medium, High, Critical)
- `assigned_to` (Link: User)
- `status` (Select: Backlog, Sprint Backlog, In Progress, Testing, Done)

### 14. AP Task
**Purpose**: Granular tasks (Agile or general)
- `project` (Link: AP Project)
- `parent_type` (Select: AP User Story, AP Sprint, AP WBS Element, AP Phase)
- `parent` (Dynamic Link)
- `task_id` (Data)
- `title` (Data)
- `description` (Text Editor)
- `assigned_to` (Link: User)
- `estimated_hours` (Float)
- `actual_hours` (Float)
- `start_date` (Date)
- `end_date` (Date)
- `priority` (Select: Low, Medium, High, Critical)
- `status` (Select: To Do, In Progress, Review, Done, Blocked)
- `blocked_reason` (Text)

### 15. AP Agile Board
**Purpose**: Kanban/Scrum board configuration
- `project` (Link: AP Project)
- `board_name` (Data)
- `board_type` (Select: Kanban, Scrum)
- `sprint` (Link: AP Sprint) - for Scrum boards
- Child Table: columns
  - `column_name` (Data)
  - `status_mapping` (Link: workflow state)
  - `wip_limit` (Int)

## Waterfall Methodology Doctypes

### 16. AP Phase
**Purpose**: Sequential project phases
- `project` (Link: AP Project)
- `phase_name` (Data)
- `phase_type` (Select: Initiation, Planning, Execution, Testing, Deployment, Closure)
- `sequence` (Int)
- `start_date` (Date)
- `end_date` (Date)
- `baseline_start_date` (Date)
- `baseline_end_date` (Date)
- `phase_gate_criteria` (Text)
- `status` (Select: Not Started, In Progress, Gate Review, Completed)
- `predecessor_phase` (Link: AP Phase)

### 17. AP Milestone
**Purpose**: Key project milestones
- `project` (Link: AP Project)
- `phase` (Link: AP Phase)
- `milestone_name` (Data)
- `description` (Text)
- `target_date` (Date)
- `actual_date` (Date)
- `deliverables` (Text)
- `status` (Select: Planned, In Progress, Achieved, Missed)
- `is_critical` (Check)

### 18. AP Dependency
**Purpose**: Task/Phase dependencies
- `project` (Link: AP Project)
- `predecessor_type` (Select: AP Task, AP Phase, AP Milestone)
- `predecessor` (Dynamic Link)
- `successor_type` (Select: AP Task, AP Phase, AP Milestone)
- `successor` (Dynamic Link)
- `dependency_type` (Select: Finish-to-Start, Start-to-Start, Finish-to-Finish, Start-to-Finish)
- `lag_days` (Int)

## Lean Methodology Doctypes

### 19. AP Value Stream
**Purpose**: Map value streams
- `project` (Link: AP Project)
- `value_stream_name` (Data)
- `description` (Text)
- `start_activity` (Data)
- `end_activity` (Data)
- Child Table: activities (Link to AP Lean Activity)

### 20. AP Lean Activity
**Purpose**: Individual activities in value stream
- `project` (Link: AP Project)
- `value_stream` (Link: AP Value Stream)
- `activity_name` (Data)
- `activity_type` (Select: Value-Adding, Non-Value-Adding Necessary, Waste)
- `cycle_time` (Float) - minutes
- `wait_time` (Float) - minutes
- `lead_time` (Float) - calculated
- `sequence` (Int)

### 21. AP Waste Log
**Purpose**: Track 7 wastes of Lean
- `project` (Link: AP Project)
- `activity` (Link: AP Lean Activity)
- `waste_type` (Select: Transport, Inventory, Motion, Waiting, Overproduction, Over-Processing, Defects, Unused Talent)
- `description` (Text)
- `impact` (Select: Low, Medium, High)
- `elimination_plan` (Text)
- `status` (Select: Identified, Action Planned, In Progress, Eliminated)

## Custom Roles

1. **AP Project Manager**: Full access to all AP doctypes
2. **AP Team Member**: Read/Write on tasks, user stories, issues
3. **AP Stakeholder**: Read-only on projects, reports
4. **AP Administrator**: System configuration

## Reports & Dashboards

### Agile Reports
1. **Sprint Burndown Chart**: Story points/hours burned per day
2. **Velocity Chart**: Average story points per sprint
3. **Cumulative Flow Diagram**: Work items by status over time
4. **Sprint Report**: Completed vs planned work

### Waterfall Reports
1. **Gantt Chart**: Timeline view with dependencies
2. **Milestone Tracker**: Status of all milestones
3. **Baseline Variance**: Planned vs actual timeline
4. **Phase Gate Report**: Gate criteria status

### Lean Reports
1. **Value Stream Map**: Visual flow with times
2. **Waste Analysis**: Waste by type and frequency
3. **Lead Time Trend**: Lead time over time
4. **Cycle Time Analysis**: Cycle time by activity

### Universal Reports
1. **Project Dashboard**: KPIs, status, health
2. **Risk Matrix**: Probability vs Impact
3. **Change Log**: All change requests
4. **Resource Utilization**: Allocation vs capacity
5. **Budget Variance**: Planned vs actual costs

## Workflow States

### AP Change Request
- Draft → Submitted → Under Review → Approved/Rejected → Implemented

### AP Issue Log
- Open → In Progress → Resolved → Closed

### AP User Story
- Backlog → Sprint Backlog → In Progress → Testing → Done

### AP Phase
- Not Started → In Progress → Gate Review → Completed

## Module Homepage Features
- Methodology selection wizard (first launch)
- Project list with filters by methodology
- Quick stats: Active projects, at-risk projects, upcoming milestones
- Recent activities feed
- Quick actions: Create project, Create sprint, Log issue
- Methodology-specific navigation panels

## Integration Points
- Link to ERPNext Project (optional reference)
- Link to Employee (resource management)
- Link to User (assignments)
- Link to Item (for resource planning)
- Link to Company (multi-company support)
