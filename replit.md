# Placement Portal

## Overview

The Placement Portal is a Django-based web application designed to help educational institutions manage student placement activities. The system allows employees/staff to track students, schedule company interviews, record interview results, and monitor placement statistics. It features a complete CRUD interface for managing student data, interview scheduling, and result tracking with user authentication and role-based access control.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Framework
- **Django 5.0.14** - Python web framework following MVC pattern
- **Django Bootstrap5** - UI framework integration for responsive design
- **SQLite Database** - Default Django database for development (easily configurable for production databases)

### Authentication System
- Django's built-in authentication system
- Custom Employee model extending User model with one-to-one relationship
- Session-based authentication with login/logout functionality
- User registration with custom signup forms

### Data Models
- **Employee Model** - Extends Django User with timestamps
- **Student Model** - Core entity with placement data, course scores (DSA, WebD, React), and status tracking
- **Interview Model** - Company interview scheduling with date and user association
- **InterviewResult Model** - Many-to-many relationship between students and interviews with result outcomes

### Application Structure
- Single Django app called "employees" containing all business logic
- Template-based rendering using Django's template system
- Form-based data input with Django Forms for validation
- Admin interface for data management

### URL Routing
- Root URLs handled by main project
- App-specific URLs for students, interviews, authentication
- RESTful URL patterns for CRUD operations

### Frontend Architecture
- Server-side rendered templates using Django template engine
- Bootstrap 5 for responsive UI components
- Base template with navigation and messaging system
- Form validation and error handling

### Data Management
- Django ORM for database operations
- Model-based data validation
- Pagination for large datasets
- Search functionality for students
- CSV export capabilities

### Security Features
- CSRF protection on all forms
- Login required decorators for protected views
- User-specific data isolation (users only see their own data)
- Django's built-in security middleware

## External Dependencies

### Python Packages
- **Django 5.0.14** - Main web framework
- **django-bootstrap5 25.2** - Bootstrap integration for Django templates

### Database
- SQLite (default) - File-based database for development
- Easily configurable for PostgreSQL, MySQL, or other databases in production

### Frontend Libraries
- Bootstrap 5 CSS/JS - Responsive design framework (loaded via CDN through django-bootstrap5)

### Development Tools
- Django management commands for database migrations
- Custom management command for seeding test data
- Django admin interface for data administration