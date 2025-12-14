---
id: 001
title: Create Evolution of Todo Project Constitution
stage: constitution
date: 2025-12-12
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: Shaheer Niazi
command: Initial constitution creation
labels: ["constitution", "project-setup", "hackathon", "spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - None (constitution document)
---

## Prompt

You are a Senior Project Architect responsible for establishing the foundational guidelines for a new software project. Your task is to create a comprehensive Project Constitution for the "Evolution of Todo" hackathon.

Use the detailed project description provided below as the single source of truth for all project requirements, phases, and technical decisions. The constitution must be clear, well-structured, and serve as the guiding document for the AI development agents who will build the project.

Instructions:

Generate a complete project constitution in Markdown format that includes the following sections:

1. Project Title:
    - The Evolution of Todo

2. Core Philosophy & Guiding Principles:
    - Spec-Driven Development: All work must be guided by specification files located in the /specs directory, managed by GitHub Spec-Kit Plus.
    - AI-First Implementation: The primary method of implementation will be through AI agents (Claude Code), minimizing manual boilerplate coding.
    - Progressive Evolution: The project will evolve in distinct phases, starting from a simple CLI and culminating in a cloud-native distributed system. Each phase builds upon the last.
    - Infrastructure as Code (and Spec): Later phases will use specs and AI-driven tools (kubectl-ai, kagent, Gordon) to define and deploy infrastructure, treating configuration and architecture as code.
    - Stateless & Decoupled Architecture: Emphasize stateless services, especially in Phase III and beyond, to ensure scalability and resilience.

3. High-Level Technology Stack:
    - Summarize the key technologies for each phase.

4. Monorepo & Directory Structure:
    - Define the primary monorepo structure containing /frontend, /backend, and the /specs directory as managed by Spec-Kit.
    - Crucially, mandate the creation of a top-level folder for each of the five project phases with required files (specs.md, task.md, plan.md, implementation.md).

5. Agent Skills and Tools:
    - Explain discrete functionalities, often exposed as MCP Tools or other API functions.
    - Explain that as the project advances, the agent will either gain new skills or delegate tasks to specialized "sub-agents".

6. Phase-by-Phase Execution Plan:
    - For each of the five phases, create a summary that includes objective, key requirements, technology stack, deliverables, and acceptance criteria.

7. UI and Advanced Features:
    - Acknowledge that while the base UI is defined (Next.js, ChatKit), the implementation of advanced features in later phases may require integrating different or specialized UI component libraries as needed.

## Response snapshot

Created a comprehensive Project Constitution for the "Evolution of Todo" hackathon containing 14 major sections:

1. **Project Title** - "The Evolution of Todo" with overview
2. **Core Philosophy (7 Principles)** - SDD, AI-First, Progressive Evolution, IaC, Stateless Architecture, TDD, Security
3. **Technology Stack** - Detailed stack for all 5 phases (CLI → Web → AI → K8s → Cloud)
4. **Monorepo Structure** - Complete directory layout with mandatory phase folders and required files
5. **Agent Skills & Tools** - Core and phase-specific capabilities, sub-agent architecture
6. **Phase-by-Phase Execution** - Comprehensive plans for all 5 phases with objectives, requirements, tech stack, deliverables, and acceptance criteria
7. **UI & Advanced Features** - Base framework (Next.js, Tailwind, ChatKit) and progressive features
8. **Quality Standards** - Code quality, testing, and documentation requirements
9. **Security & Compliance** - Security principles, GDPR, audit logging
10. **Development Workflow** - Spec-driven workflow, Git practices, CI/CD pipeline
11. **PHR Requirements** - Mandatory documentation of AI interactions with routing rules
12. **ADR Guidelines** - When and how to document architectural decisions
13. **Governance** - Constitutional authority, amendment process, compliance checks
14. **Success Metrics** - Measurable KPIs for each phase

The constitution provides clear guidance for:
- **5 Progressive Phases**: CLI App → Full-Stack Web → AI Chatbot → Local K8s → Cloud-Native
- **Technology Evolution**: Python/CLI → Next.js/FastAPI → LangChain/LLM → Docker/K8s → Terraform/Kafka/Istio
- **Agent Architecture**: Core skills + phase-specific skills + specialized sub-agents
- **Quality Gates**: 80% test coverage, security scanning, code review requirements
- **Documentation Standards**: PHRs for all interactions, ADRs for significant decisions

## Outcome

- ✅ Impact: Comprehensive project constitution established, providing complete guidance for all 5 hackathon phases
- 🧪 Tests: None (documentation artifact)
- 📁 Files: Created .specify/memory/constitution.md (768 lines)
- 🔁 Next prompts: Create phase-1-cli-app directory structure and initial specs, or begin Phase I implementation
- 🧠 Reflection: Constitution successfully covers all requirements with clear principles, detailed phase plans, and governance structure. Ready to guide AI agents through progressive implementation.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): Manual review - PASS (all sections complete, well-structured, actionable)
- Prompt variant (if applicable): Initial constitution creation
- Next experiment (smallest change to try): Create Phase I directory structure and populate with specs.md, task.md, plan.md, implementation.md templates
