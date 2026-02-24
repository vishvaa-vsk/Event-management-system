Use Case: Event Management System API
Scenario
You are building a backend for an Event Management platform.
The system should allow:
• Create events
• List events
• Register participants
• Fetch participant details
• Filter events by location
No real database (V1.0).
Use in-memory storage.
Architecture Overview (Clean Architecture)
Client
 ↓
Controller Layer (API)
 ↓
Service Layer (Business Logic)
 ↓
Repository Layer (Data Handling)
 ↓
In-Memory Storage
Each layer must have a single responsibility.
Enterprise Folder Structure
event_management_api/
│
├── app/
│ ├── main.py
│
│ ├── core/
│ │ ├──db.py
│
│ ├── controllers/
│ │ ├── event_controller.py
│ │ └── participant_controller.py
│
│ ├── services/
│ │ ├── event_service.py
│ │ └── participant_service.py
│
│ ├── repositories/
│ │ ├── event_repository.py
│ │ └── participant_repository.py
│
│ ├── schemas/
│ │ ├── event_schema.py
│ │ └── participant_schema.py
│
│ ├── dependencies/
│ │ └── service_dependency.py
│
│ └── middleware/
│ ├── cors_middleware.py
│
├── .env
├── requirements.txt
└── README.md
Responsibility of Each Layer
1⃣ Controllers (API Layer)
📂 controllers/
Responsible for:
• Defining routes
• Handling HTTP methods
• Calling services
• Returning responses
Should NOT:
• Contain business logic
• Directly access data storage
Example endpoints to implement:
Event APIs
• GET /events
• POST /events
• GET /events/{event_id}
• GET /events?location=Chennai
Participant APIs
• POST /participants
• GET /participants/{id}
2⃣ Services (Business Logic Layer)
📂 services/
Responsible for:
• Business rules
• Validation logic
• Calling repository layer
• Handling special conditions
Example logic:
• Prevent duplicate event names
• Ensure event capacity is not exceeded
• Ensure participant email is unique
Services should NOT:
• Handle HTTP exceptions directly
• Return raw HTTP responses
3⃣ Repositories (Data Layer)
📂 repositories/
Responsible for:
• Storing data (in-memory list)
• Fetching data
• Updating data
Should NOT:
• Contain business logic
• Know about HTTP
Example responsibilities:
• Save event
• Find event by ID
• Filter events by location
• Save participant
4⃣ Schemas (Validation Layer)
📂 schemas/
Use Pydantic models for:
• EventCreate
• EventResponse
• ParticipantCreate
• ParticipantResponse
Define:
• Required fields
• Field validation (min_length, gt, etc.)
• Optional fields
5⃣ Dependencies
📂 dependencies/
Responsible for:
• Injecting services into controllers
• Managing repository instances
This ensures:
• Singleton repositories
• Clean dependency injection
• Easy replacement later
6⃣ Middleware
📂 middleware/
Add:
• CORS middleware
7⃣ Core Folder
📂 core/
Contains:
• Environment config loader
Sample API Documentation
Students must implement these endpoints.
Event APIs
 Create Event
POST /events
Request Body
{
 "name": "Python Workshop",
 "location": "Chennai",
 "capacity": 100
}
Response
{
 "id": 1,
 "name": "Python Workshop",
 "location": "Chennai",
 "capacity": 100
}
2⃣ List All Events
GET /events
Response
[
 {
 "id": 1,
 "name": "Python Workshop",
 "location": "Chennai",
 "capacity": 100
 }
]
3⃣ Get Event by ID
GET /events/1
4⃣ Filter by Location
GET /events?location=Chennai
Participant APIs
5⃣ Register Participant
POST /participants
Request
{
 "name": "Bhuvaneswari",
 "email": "bhuvi@email.com",
 "event_id": 1
}
Business Rules
• Event must exist
• Event must not exceed capacity
• Email must be unique
6⃣ Get Participant
GET /participants/1
Expected Execution Flow
Example: Register Participant
Request
 ↓
Participant Controller
 ↓
Participant Service
 ↓
Event Repository (check capacity)
 ↓
Participant Repository (save)
 ↓
Response