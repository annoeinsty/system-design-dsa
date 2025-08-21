# Login Service - System Design

## Requirements
- User authentication
- Session management
- Scalability & fault tolerance

## High-Level Design
- API Gateway → Routes requests
- Auth Service (JWT/OAuth2) → Handles login/logout
- Database → Stores user credentials (hashed passwords)
- Cache (Redis) → Session tokens for quick validation

## Fault Tolerance
- Load balancers
- Multi-region deployment
- Circuit breakers
