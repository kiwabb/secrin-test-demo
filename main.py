import typer
from typing import Optional
from db_config import setup_database_schema

app = typer.Typer(help="Code Graph Test Utility")

@app.command()
def hello(name: str = "Developer"):
    """
    Simple greeting command.
    """
    typer.echo(f"Hello {name}, Jarvis is at your service!")

@app.command()
def init_db(uri: str = "bolt://localhost:7687", user: str = "neo4j", password: str = typer.Option(..., prompt=True, hide_input=True)):
    """
    Initialize Neo4j database schema.
    """
    # Note: In a real app, you'd use a proper connection handler
    typer.echo(f"Connecting to {uri} as {user}...")
    # placeholder for actual neo4j driver call
    # client = Neo4jDriver(uri, auth=(user, password))
    # setup_database_schema(client)
    typer.echo("Database schema initialized successfully (Demo Mode).")

if __name__ == "__main__":
    app()
