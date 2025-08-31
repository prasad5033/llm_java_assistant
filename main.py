# main.py

import shutil
from pathlib import Path
from fastapi import FastAPI
from nicegui import ui, app

from llm_logic import generate_test_cases, review_java_class
from utils import save_to_file, send_email_with_attachment

# Define the FastAPI app that will serve the NiceGUI UI
fastapi_app = FastAPI()

# --- UI State Management ---
# Using a dictionary to hold the state of the UI elements
state = {
    "role": "Developer",
    "dest_path": "",
    "email": "",
    "file_content": None,
    "file_name": ""
}

# --- Backend Logic on Submit ---
async def handle_submit():
    """Main function to orchestrate the backend process."""
    if not state["file_content"]:
        ui.notify("Please upload a Java file first.", color="negative")
        return

    role = state["role"]
    java_code = state["file_content"]
    dest_path = state["dest_path"]
    email = state["email"]

    if not dest_path or not email:
        ui.notify("Destination Path and Email-ID are required.", color="negative")
        return

    ui.notify("Processing your request... Please wait.", color="info")

    try:
        output_content = ""
        output_filename = ""
        email_subject = ""
        
        if role == "Developer":
            output_filename = f"Test_{state['file_name']}"
            email_subject = f"JUnit 5 Tests for {state['file_name']}"
            # Call the LLM logic for generating test cases
            output_content = generate_test_cases(java_code)
            
        elif role == "Reviewer":
            output_filename = f"Review_{Path(state['file_name']).stem}.txt"
            email_subject = f"Code Review for {state['file_name']}"
            # Call the LLM logic for generating a review
            output_content = review_java_class(java_code)

        # 1. Save the output file to the destination path
        saved_file_path = save_to_file(output_content, dest_path, output_filename)
        
        # 2. Send the email with the file as an attachment
        email_body = f"Please find the attached file: {output_filename}"
        send_email_with_attachment(email, email_subject, email_body, saved_file_path)

        ui.notify("Process completed successfully!", color="positive")

    except Exception as e:
        ui.notify(f"An error occurred: {e}", color="negative")
        print(f"Error details: {e}")


# --- User Interface Definition ---
@ui.page('/')
def index():
    ui.label('LLM-Powered Java Assistant').classes('text-h4 font-bold text-center my-4')

    with ui.card().classes('w-full max-w-2xl mx-auto'):
        # 1. File Upload
        def on_upload(e):
            """Handle file upload event."""
            if e.content:
                state["file_name"] = e.name
                # Read content as utf-8 string
                state["file_content"] = e.content.read().decode('utf-8')
                ui.notify(f"Uploaded {e.name}", color="positive")
            else:
                state["file_name"] = ""
                state["file_content"] = None
        
        ui.upload(on_upload=on_upload, auto_upload=True, label="Upload .java file").classes('w-full')
        
        # 2. Role Selection
        ui.select(
            options=["Developer", "Reviewer"],
            label="Select Role",
            value=state["role"]
        ).classes('w-full').bind_value(state, 'role')

        # 3. Destination Path
        ui.input(
            label="Destination Path",
            placeholder="e.g., C:/Users/YourUser/Desktop/output",
            value=state["dest_path"]
        ).classes('w-full').bind_value(state, 'dest_path')

        # 4. Email ID
        ui.input(
            label="Email-ID",
            placeholder="e.g., user@example.com",
            value=state["email"]
        ).classes('w-full').bind_value(state, 'email')
        
        # 5. Submit Button
        ui.button("Submit", on_click=handle_submit).classes('w-full mt-4')


# Mount the NiceGUI app onto the FastAPI server
ui.run_with(fastapi_app)
