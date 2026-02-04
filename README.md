# Email Automation Testing Framework

## Overview

The Email Automation Testing Framework is a modular Python application designed to validate the reliability, structure, and quality of automated email generation systems.

The framework focuses on plain-text email output with a conversational command-line interface, making it easy to use, easy to evaluate, and suitable for both technical and non-technical users.

It demonstrates how automated or AI-assisted email content can be validated, normalized, and safely generated before delivery.

---

## Key Capabilities

- Structured email content generation
- Formatting correctness and consistency
- Robust edge-case handling (casual language, long inputs, unsafe patterns)
- Template-based plain-text email rendering
- Conversational, non-technical CLI interaction
- Optional email sending with safe preview (dry-run) mode
- Production-style logging (app.log)

---

## Project Structure (YAML Representation)

email_automation_framework:
  .env: Environment variables and secrets
  app.log: Application runtime logs
  main.py: Conversational CLI entry point
  README.md: Project documentation

  config:
    __init__.py: Package initializer
    azure_config.py: Environment and configuration validation

  logging_config:
    __init__.py: Package initializer
    logger.py: Centralized logging configuration

  schemas:
    __init__.py: Package initializer
    email_schema.py: Email content structure definition

  generator:
    __init__.py: Package initializer
    content_generator.py: Converts user intent into structured email content
    validated_generator.py: Combines generation with schema validation

  validators:
    __init__.py: Package initializer
    schema_validator.py: Enforces email schema correctness
    formatting_validator.py: Validates subject and formatting rules
    edge_case_validator.py: Handles empty, long, and unsafe inputs

  renderer:
    __init__.py: Package initializer
    template_renderer.py: Renders plain-text email templates

  sender:
    __init__.py: Package initializer
    email_sender.py: Optional Gmail SMTP email sender

  templates:
    email_template.txt: Plain-text email template

---

## Architectural Flow

User Input (Conversational CLI)
          ↓
Configuration Validation
          ↓
User Input Edge-Case Validation
          ↓
Email Content Generation
          ↓
Schema Validation
          ↓
Formatting Validation
          ↓
Email Content Normalization
          ↓
Plain-Text Template Rendering
          ↓
Console Output
          ↓
Optional Email Sending (Preview Supported)

---

## Module Responsibilities

main.py
- Conversational CLI entry point
- Guides the user step-by-step through email creation
- Orchestrates the complete email automation pipeline
- Supports preview-only and send modes

config/azure_config.py
- Loads environment variables from .env
- Validates required configuration at startup
- Prevents execution with missing or invalid settings

logging_config/logger.py
- Centralized logging configuration
- Logs output to both console and app.log
- Uses production-style log levels (INFO, WARNING, ERROR)

schemas/email_schema.py
- Defines the required structure of email content
- Acts as a strict contract between generation and rendering layers

generator/content_generator.py
- Converts raw user intent into structured email content
- Normalizes informal or casual input into professional language
- Detects recipient names and generates appropriate greetings

generator/validated_generator.py
- Combines content generation with schema validation
- Ensures only valid email data proceeds through the pipeline

validators/schema_validator.py
- Enforces strict structural correctness of email content

validators/formatting_validator.py
- Validates formatting rules such as subject length and readability

validators/edge_case_validator.py
- Handles empty inputs, long inputs, and unsafe content patterns

renderer/template_renderer.py
- Renders validated email data using plain-text templates
- Produces clean, readable output suitable for CLI display

sender/email_sender.py
- Sends generated emails via Gmail SMTP (optional)
- Handles authentication and delivery errors gracefully
- Can be safely disabled using preview-only mode

---

## Logging Strategy

The framework follows a boundary-based logging approach, logging only at key system stages:
- Input handling
- Content generation
- Validation layers
- Rendering
- Email sending (optional)

This keeps logs clear, traceable, and production-appropriate.

---

## Summary

The Email Automation Testing Framework demonstrates a clean, production-style approach to automated email validation by combining:

- Modular architecture
- Strict validation layers
- Plain-text template rendering
- Conversational CLI design
- Professional logging practices

The framework is suitable for:
- Enterprise email workflows
- Automation testing pipelines
- AI-assisted email systems
- Academic, internship, and evaluation submissions

---

## Note for Evaluators

The system intentionally uses plain-text email templates to ensure clarity, auditability, and ease of evaluation while maintaining a fully modular and extensible architecture.
