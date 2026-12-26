# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI by defining routes, validating request data, and returning JSON responses.

## 📝 Tasks

### 🛠️ Create the FastAPI Application

#### Description
Set up a FastAPI application and an in-memory list that represents a collection of resources.

#### Requirements
Completed program should:

- Import and create a `FastAPI` application.
- Define a Pydantic model for the resource.
- Start with an empty in-memory list or provide two example records.
- Run the API locally with `uvicorn starter_code:app --reload`.

### 🛠️ Build a Create Route

#### Description
Add a `POST` route that validates and adds a resource to the in-memory collection.

#### Requirements
Completed program should:

- Add a route that accepts a Pydantic model.
- Generate a unique integer ID for each new resource.
- Add the resource to the collection.
- Return the created resource with status code `201`.

### 🛠️ Build Read Routes

#### Description
Add routes that return all resources or a single resource by ID.

#### Requirements
Completed program should:

- Add a `GET` route that returns all resources.
- Add a `GET` route that returns one resource by ID.
- Return HTTP status `404` when an ID does not exist.
- Include a helpful detail message in `404` responses.

### 🛠️ Build Update and Delete Routes

#### Description
Complete the API by allowing existing resources to be updated or deleted.

#### Requirements
Completed program should:

- Add a `PUT` route that replaces an existing resource.
- Add a `DELETE` route that removes an existing resource.
- Return HTTP status `404` for unknown resource IDs.
- Return a clear success response after an update or deletion.
