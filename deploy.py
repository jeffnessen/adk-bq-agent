
import os
import yaml
import vertexai
from vertexai import agent_engines
from vertexai.preview import reasoning_engines
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.DEBUG)

def main():
    """Deploys the ADK agent to Vertex AI Agent Engine."""

    # Load Agent Config
    agent_dir = "adk_bq_agent"

    # Load environment variables from .env file
    env_file = f"./{agent_dir}/.env"
    if not os.path.exists(env_file):
        print(f"Error: .env file not found at {env_file}")
        print("Please create the .env file with the required configuration.")
        return

    load_dotenv(env_file)

    # Load config from agents (Params and dependencies for deploy)
    config_file = f"./{agent_dir}/config.yaml"
    if not os.path.exists(config_file):
        print(f"Error: config.yaml file not found at {config_file}")
        return

    with open(config_file, 'r') as f:
        config = yaml.safe_load(f)

    # For Vertex AI SDK
    project_id = os.environ.get("GOOGLE_CLOUD_PROJECT")
    location = os.environ.get("GOOGLE_CLOUD_LOCATION")
    bucket = os.environ.get("GOOGLE_CLOUD_BUCKET")

    if not all([project_id, location, bucket]):
        print("Error: GOOGLE_CLOUD_PROJECT, GOOGLE_CLOUD_LOCATION, and GOOGLE_CLOUD_BUCKET must be set in the .env file.")
        return

    # Instantiate Agent from Directory
    import importlib
    agent_module = importlib.import_module(f"{agent_dir.replace('/', '.')}.agent")

    adk_agent = reasoning_engines.AdkApp(
        agent=agent_module.root_agent,
    )

    # Deploy on Agent Engine
    vertexai.init(
        project=project_id,
        location=location,
        staging_bucket=bucket,
    )

    # Read Requirements for Agent from config file
    requirements = config['deploy']['dependencies']

    # Extra packages from agent folder
    extra_packages = [agent_dir]

    # Load Variables on env_vars dict
    env_vars = {k: v for k, v in os.environ.items() if k.startswith("BIGQUERY_") or k.startswith("ROOT_AGENT_")}


    # Deploy the Agent on AI Engine
    remote_agent = agent_engines.create(
        agent_engine=adk_agent,
        requirements=requirements,
        extra_packages=extra_packages,
        display_name=config['agent_display_name'],
        description=config['agent_description'],
        env_vars=env_vars
    )

    print(f"Agent {remote_agent.display_name} deployed successfully!")
    print(f"Resource Name: {remote_agent.resource_name}")

if __name__ == "__main__":
    main()
