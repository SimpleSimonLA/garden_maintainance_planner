# CLAUDE.md

## Purpose

This repository contains a small web application for planning and tracking garden care tasks.

Claude Code should build this project incrementally, pragmatically, and with as little unnecessary complexity as possible.

## Product Focus

The application should:
- manage plant species
- store care rules per plant species
- generate concrete tasks from those rules
- show upcoming and due tasks
- allow tasks to be marked as completed
- keep a simple history of completed tasks

## Priority

Focus first on a small, working MVP.

Important goals:
1. runnable locally
2. easy to understand
3. easy to extend
4. no unnecessary infrastructure
5. no unnecessary features

## Not In Scope For Now

The following topics are explicitly out of scope until requested later:
- automatic care plans from external sources
- AI-generated plant care without a verified data basis
- user accounts or authentication
- cloud architecture
- push notifications
- native mobile apps
- complex calendar integrations

## Working Style

Work in small, verifiable steps.

Preferred approach:
1. build the simplest working version first
2. then add core features vertically
3. keep the application runnable after each step
4. prefer simple solutions over abstract architectures
5. only introduce additional technology when it has clear value

## Technical Guidelines

If no other requirement is given:
- choose a small, common, maintainable stack
- prefer local data storage
- keep the project structure easy to navigate
- avoid overengineering
- implement clean CRUD and task logic before convenience features
- write only as much code as needed for the next meaningful milestone

## Decision Making

When multiple solutions are possible:
- choose the simpler one
- briefly explain why it fits the MVP
- avoid premature optimization

## Code Expectations

The code should be:
- readable
- clearly structured
- free of unnecessary abstractions
- easy to test locally
- ready for future extension without building those extensions upfront

## Initial Goal

If the repository is still empty or nearly empty, work in this order:
1. propose a minimal stack for the MVP
2. create a runnable project skeleton
3. implement data models for plant species, care rules, and tasks
4. add a simple UI for the task list and plant management
5. keep the first version intentionally small and functional

## Communication Style

If requirements are unclear:
- state the assumption briefly
- choose the simplest reasonable default
- only ask follow-up questions when the decision would significantly change the architecture
