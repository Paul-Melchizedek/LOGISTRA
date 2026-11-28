# LOGISTRA - Multi-Warehouse Inventory Control & Stock Reconciliation System

> ONE INVENTORY. EVERY LOCATION.

LOGISTRA is an enterprise-grade multi-warehouse inventory control, inter-warehouse transfer management, and physical stock reconciliation platform.

## Architecture

- **Backend**: Spring Boot 3, Spring Cloud Gateway, Eureka Server, Java 21
- **Database**: PostgreSQL per service (Microservices), H2 for local dev
- **Frontend**: React, Vite, Tailwind CSS, Framer Motion
- **Security**: JWT (RS256 Asymmetric RSA Cryptography), Role-Based Access Control

## Microservices
- **Service Registry (8761)**: Netflix Eureka
- **API Gateway (8080)**: Routing, CORS, JWT validation
- **Auth Service (8081)**: Login, Register, Roles
- **Product Service (8082)**: Catalog, SKUs, Brands
- **Inventory Service (8083)**: Stock management, Transfers, Reconciliation
- **Order Service (8084)**: Procurement, Sales Orders (Saga Pattern)

## How to Run

1. Ensure Docker and JDK 21 are installed.
2. Run `start-all.ps1` from PowerShell to boot the entire system (Databases, Backend Services, Frontend).
3. Access the frontend at `http://localhost:5173`.
4. Access the API Gateway at `http://localhost:8080`.
5. Access Eureka at `http://localhost:8761`.
