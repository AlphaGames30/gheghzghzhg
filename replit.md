# Overview

This is a Python Discord bot application built with discord.py that provides basic Discord functionality with a robust hosting architecture. The bot features a dual-service design with both Discord bot functionality and a web server for status monitoring and health checks. It's designed for deployment on cloud platforms like Render with automatic reconnection capabilities and comprehensive logging.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Core Application Structure
The application follows a modular architecture with separation of concerns:

- **bot.py**: Contains the Discord bot logic, event handlers, and command definitions using discord.py library
- **main.py**: Application orchestrator that manages both the Discord bot and web server in parallel threads
- **Threading Model**: Uses Python threading to run Discord bot and Flask web server concurrently

## Bot Framework Design
- **Command Prefix**: Uses '!' as the default command prefix
- **Intents Configuration**: Enables message content, members, and guilds intents for full Discord API access
- **Custom Help System**: Removes default help command to implement custom help functionality
- **Error Handling**: Implements custom exception classes (BotConfigurationError) for configuration validation

## Hosting and Reliability Architecture
- **Dual Service Model**: Runs Discord bot alongside a Flask web server for health monitoring
- **Heartbeat System**: Web server provides health check endpoints to prevent platform sleep/hibernation
- **Automatic Reconnection**: Implements exponential backoff retry logic for Discord connection failures
- **Signal Handling**: Graceful shutdown mechanism using SIGTERM and SIGINT signal handlers
- **Comprehensive Logging**: Multi-handler logging system with both console and file output

## Configuration Management
- **Environment Variables**: Uses python-dotenv for secure token and configuration management
- **Token Validation**: Startup validation to ensure Discord token is properly configured
- **Runtime Configuration**: Dynamic configuration loading with error handling

## Deployment Strategy
- **Cloud Platform Ready**: Designed for deployment on platforms like Render with proper health check endpoints
- **Port Management**: Configurable port binding for web server component
- **Process Management**: Thread-safe bot instance management with proper cleanup

# External Dependencies

## Core Discord Integration
- **discord.py (>=2.6.0)**: Primary Discord API library for bot functionality
- **python-dotenv (>=1.0.0)**: Environment variable management for secure configuration

## Web Server Components
- **Flask (>=3.0.0)**: Lightweight web framework for status monitoring endpoints
- **waitress (>=3.0.0)**: Production-ready WSGI server for Flask application

## Additional Libraries
- **aiohttp (>=3.8.0)**: Asynchronous HTTP client library for enhanced networking capabilities
- **psutil (>=5.9.0)**: System and process monitoring utilities for performance tracking

## Platform Services
- **Discord API**: Primary integration for bot functionality and guild management
- **Cloud Hosting Platform**: Designed for deployment on services like Render with health check requirements
- **Environment Variable Storage**: Relies on platform-provided environment variable management for secure token storage