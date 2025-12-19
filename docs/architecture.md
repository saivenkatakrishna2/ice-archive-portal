# ICE Archive Portal – System Architecture (Week 1)

## Purpose
The ICE Archive Portal is designed to provide a secure and privacy-focused platform
for collecting and preserving testimonies related to ICE raids in Chicago. The system
ensures that personal identities are protected through anonymization and controlled
access.

## System Components

### Backend (Django + Django REST Framework)
The backend is responsible for handling all business logic, including data storage,
privacy protection, and role-based access control. Django models define structured
storage for anonymized testimonies, media references, and searchable tags.

### Database (PostgreSQL)
PostgreSQL is used to securely store anonymized testimony data, metadata such as
location and incident type, approval status, and relationships between testimonies
and media files.

### Frontend (React.js)
The frontend will provide a user interface for submitting testimonies, moderating
content, and searching approved stories. It communicates with the backend using
RESTful APIs.

## Privacy & Security Design
No personally identifiable information (PII) is stored in the database. Each testimony
is identified using a randomly generated UUID. Moderator approval is required before
any testimony becomes publicly searchable.

## Conclusion
Week 1 establishes the foundational architecture, data models, and secure setup
required to support future features such as anonymized uploads, moderation, and
search functionality.
