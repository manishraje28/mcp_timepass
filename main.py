"""
FastMCP quickstart example.

cd to the `examples/snippets/clients` directory and run:
    uv run server fastmcp_quickstart stdio
"""
import os
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("AI sticky notes")
NOTES_FILE=os.path.join(os.path.dirname(__file__), "notes.txt")

def ensure_file():
    if not os.path.exists(NOTES_FILE):
        with open(NOTES_FILE,"w") as f:
            f.write("")

@mcp.tool()
def add_note(message:str)->str:
    """
    Append a new note to the sticky note file.
    Args:
        message (str): The note content to be added
    Returns:
        str: Confirmation message indicating the note was saved.

    """
    ensure_file()
    with open(NOTES_FILE,"a") as f:
        f.write(message + "\n")
    return  "Note Saved"


@mcp.tool()
def read_notes()->str:
    """
       Append a new note to the sticky note file.
       Args:
           message (str): The note content to be added
       Returns:
           str: Confirmation message indicating the note was saved.

       """
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        content= f.read().strip()
    return content or "No notes yet"

@mcp.resource("notes://latest")
def get_latest_notes()->str:
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        lines=f.readlines()
    return lines[-1].strip() if lines else "No notes yet"



@mcp.prompt()

def note_summary_prompt()->str:
    ensure_file()
    with open(NOTES_FILE,"r") as f:
        content=f.read().strip()
    if not content:
        return "there are no notes yet"

    return f"Summarize the current notes: {content}"