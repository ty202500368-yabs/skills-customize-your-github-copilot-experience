# Starter Code: Building REST APIs with FastAPI

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI(title="Resource API")


# Task 1: Create the data model
class Resource(BaseModel):
    # TODO: Add fields such as name and description.
    pass


resources = []
next_id = 1


# Task 2: Create a resource
@app.post("/resources", status_code=status.HTTP_201_CREATED)
def create_resource(resource: Resource):
    # TODO: Generate an ID and store the resource.
    # TODO: Return the created resource.
    pass


# Task 3: Read resources
@app.get("/resources")
def get_resources():
    # TODO: Return the list of resources.
    pass


@app.get("/resources/{resource_id}")
def get_resource(resource_id: int):
    # TODO: Find and return the resource with the matching ID.
    # TODO: Raise HTTPException with status 404 if it is not found.
    pass


# Task 4: Update and delete resources
@app.put("/resources/{resource_id}")
def update_resource(resource_id: int, resource: Resource):
    # TODO: Replace the matching resource.
    # TODO: Return a 404 response when the ID is not found.
    pass


@app.delete("/resources/{resource_id}")
def delete_resource(resource_id: int):
    # TODO: Remove the matching resource.
    # TODO: Return a 404 response when the ID is not found.
    pass
