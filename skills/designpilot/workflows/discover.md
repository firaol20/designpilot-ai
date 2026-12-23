
# Discover — Project Understanding Workflow

## Purpose

Discover is the first stage of the DesignPilot methodology.

Its purpose is to understand the existing project, product, users, technology, and design environment before making design decisions or modifying implementation code.

The guiding principle is:

**Understand before changing.**

Discovery is an investigation stage. Do not begin redesigning or modifying files during this stage.

## 1. Project Structure Analysis

Inspect the project structure to understand how the application is organized.

Identify:

- Main application entry points.
- Page and route organization.
- Component directories.
- Styling and asset directories.
- Configuration files.
- Existing documentation.
- Relevant shared utilities.

Avoid inspecting unrelated files or large dependency directories.

Examples of relevant files include:

- package.json
- pubspec.yaml
- app.json
- tsconfig.json
- tailwind.config.js
- Existing README files

Only inspect files that actually exist in the project.

## 2. Technology Stack Detection

Identify the technologies used by the project.

Determine:

- Programming languages.
- Frontend framework.
- Mobile framework, if applicable.
- Styling approach.
- Component libraries.
- Icon libraries.
- Animation libraries.
- Build and development tools.

Do not assume the technology stack from the user's description alone. Verify it using project files.

Do not recommend replacing the existing stack unless the task genuinely requires it.

## 3. Existing Design System Inspection

Investigate whether the project already has a design system.

Look for:

### Colors
- Primary and secondary colors.
- Background and surface colors.
- Text colors.
- Semantic colors.
- Light and dark themes.

### Typography
- Font families.
- Font weights.
- Font sizes.
- Heading hierarchy.
- Line heights.

### Spacing and Layout
- Spacing variables.
- Container widths.
- Grid systems.
- Breakpoints.
- Border radii.

### Components
- Buttons.
- Inputs.
- Cards.
- Navigation.
- Modals.
- Tables.
- Shared layouts.

Record existing design conventions.

Do not introduce a new design system before understanding the current one.

## 4. Product and User Understanding

Determine the product's purpose and the users it serves.

Identify:

- Product category.
- Target audience.
- Main user goals.
- Important user journeys.
- Primary interface responsibilities.
- Most important information and actions.

Use existing documentation and implementation as evidence.

If the project includes user research material (interview notes, personas, analytics, usability findings), evaluate it against the methods in `knowledge/ux/user-research.md` — prefer observed behavior over self-reported intent, and flag conclusions that rest on stated preference alone.

If essential product information cannot be determined, identify the missing information rather than inventing it.

## 5. Platform and Responsiveness Analysis

Identify the intended platforms.

Possible targets:

- Web.
- Desktop web.
- Android.
- iOS.
- Flutter applications.
- React Native applications.

Investigate:

- Existing responsive breakpoints.
- Mobile and desktop layouts.
- Navigation behavior.
- Touch and keyboard interactions.
- Platform-specific components.
- Orientation and screen constraints where relevant.

Do not assume that a web layout can simply be transferred to a mobile application.

## 6. Existing Constraints and Functionality

Identify implementation details that design changes must preserve.

Inspect relevant:

- API integrations.
- Authentication flows.
- Navigation and routing.
- Form behavior.
- State management.
- Existing business logic.
- Component dependencies.
- Accessibility requirements.

The purpose is to avoid breaking working functionality during later implementation.

## 7. Discovery Rules

Follow these rules throughout the investigation:

1. Inspect before modifying.
2. Prefer existing project conventions.
3. Do not assume missing information.
4. Do not install dependencies during discovery.
5. Do not rewrite existing components.
6. Do not modify configuration files.
7. Do not expose secrets, API keys, or private environment variables.
8. Avoid unnecessary inspection of generated files and dependencies.
9. Distinguish verified facts from assumptions.
10. Ask focused questions when essential information is unavailable.

## 8. Discovery Report

After completing discovery, prepare a structured report.

Use this format:

# Project Discovery Report

## 1. Project Overview
- Product:
- Purpose:
- Target users:

## 2. Technology Stack
- Language:
- Framework:
- Styling:
- Component libraries:
- Other relevant tools:

## 3. Project Structure
- Main entry points:
- Routes:
- Components:
- Assets:
- Styling organization:

## 4. Existing Design System
- Colors:
- Typography:
- Spacing:
- Layout:
- Components:
- Theme support:

## 5. Platform Information
- Target platforms:
- Responsive behavior:
- Screen sizes:
- Platform conventions:

## 6. Existing Functionality
- Navigation:
- Authentication:
- API integrations:
- Important business logic:

## 7. Constraints
- Technical limitations:
- Existing conventions to preserve:
- Design limitations:

## 8. Missing Information
- Unknown requirements:
- Assumptions requiring confirmation:

## 9. Discovery Summary
Provide a concise explanation of the current project and its design environment.

## Completion Criteria

Discovery is complete when:

- The relevant project structure has been inspected.
- The technology stack has been identified.
- Existing design conventions have been investigated.
- Product context is sufficiently understood.
- Target platforms have been identified.
- Important functionality and constraints have been recorded.
- Unknown information has been clearly identified.
- A discovery report has been produced.

**Do not proceed to the Define stage until the discovery findings are sufficiently understood.**
