# Module 13: JWT Authentication, Client-Side Validation, and Playwright E2E Testing

## Overview
A FastAPI and PostgreSQL web application implementing JWT-based user registration and login (`/users/register`, `/users/login`, `/users/token`, `/users/me`) paired with HTML/JavaScript front-end forms, client-side input validation, Playwright end-to-end tests, and automated CI/CD deployment to Docker Hub.

## Docker Hub Repository
- **Docker Hub Image:** https://hub.docker.com/r/ramiyamamataj/module13-jwt-auth

## Local Setup & Running Tests
1. Start the PostgreSQL database and FastAPI web containers:
   ```bash
   docker compose up -d --build
