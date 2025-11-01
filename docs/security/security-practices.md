# Security Practices

## Overview

This document outlines the security practices and measures implemented in the e-commerce application.

## Authentication & Authorization

### JWT Tokens
- **Access Token**: 24-hour expiration
- **Refresh Token**: 7-day expiration
- **Algorithm**: HS256
- **Storage**: HTTP-only cookies recommended for production (currently localStorage for development)

### Password Security
- Minimum 8 characters
- Requires uppercase, lowercase, number, and special character
- Bcrypt hashing with salt rounds: 12
- Passwords never logged or exposed in responses

### Role-Based Access Control (RBAC)
- **Customer**: Own data only
- **Admin**: Full access to all resources
- Endpoints protected by middleware

## Input Validation & Sanitization

### All User Inputs Are Sanitized
- HTML escaping to prevent XSS
- SQL injection pattern detection
- Length validation
- Type validation

### Email Validation
- Format validation (RFC 5322 compliant)
- Domain validation
- Case normalization

## Rate Limiting

### Public Endpoints
- **General API**: 100 requests/minute per IP
- **Login**: 10 attempts/minute per IP
- **Register**: 5 registrations/minute per IP

### Authenticated Endpoints
- **Standard**: 200 requests/minute per user
- **Admin**: 500 requests/minute per user

### Response
- `429 Too Many Requests` when limit exceeded
- Retry-After header included

## Security Headers

All responses include:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `X-XSS-Protection: 1; mode=block`
- `Strict-Transport-Security: max-age=31536000`
- `Content-Security-Policy`: Restrictive policy
- `Referrer-Policy: strict-origin-when-cross-origin`
- `Permissions-Policy`: Restrictive permissions

## Data Protection

### Encryption
- **In Transit**: HTTPS/TLS 1.2+
- **At Rest**: Database encryption (PostgreSQL encryption in production)
- **Passwords**: Bcrypt hashing

### Sensitive Data
- Passwords: Never stored in plain text
- API keys: Stored in environment variables
- Tokens: Short expiration times
- Database: Parameterized queries only (no SQL injection)

## Vulnerability Scanning

### Automated Scans
- **Bandit**: Static analysis for Python security issues
- **Safety**: Dependency vulnerability checking
- **Semgrep**: Pattern-based security scanning
- **Daily scans** via GitHub Actions

### Manual Reviews
- Code reviews for security issues
- Dependency updates tracked
- Security advisories monitored

## Security Best Practices

### Development
- ✅ No secrets in code
- ✅ Environment variables for configuration
- ✅ Parameterized queries only
- ✅ Input validation on all endpoints
- ✅ Error messages don't expose sensitive data

### Production Checklist
- [ ] HTTPS enabled with valid certificates
- [ ] Security headers configured
- [ ] Rate limiting enabled
- [ ] Database encryption enabled
- [ ] Secrets in secure vault (not environment variables)
- [ ] Regular security updates
- [ ] Monitoring and alerting configured
- [ ] Backup and recovery tested

## Reporting Security Issues

Report security vulnerabilities to: security@yourdomain.com

Please include:
- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if available)

## Compliance

### GDPR
- User data can be exported
- User data can be deleted (right to be forgotten)
- Data processing consent tracked

### Data Retention
- User data: Until account deletion
- Order data: 7 years (tax compliance)
- Logs: 90 days

## Security Updates

Security updates are applied:
- Immediately for critical vulnerabilities
- Within 7 days for high severity
- Monthly for medium/low severity

