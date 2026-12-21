#!/usr/bin/env python3
"""Run an OpenHands coding task in the current repository."""

import argparse
import os
import sys

from openhands.sdk import Conversation, LLM, get_logger
from openhands.tools.preset.default import get_default_agent


logger = get_logger(__name__)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("task", nargs="?", help="Task for the OpenHands agent")
    args = parser.parse_args()

    task = args.task or os.getenv("OPENHANDS_TASK")
    if not task or not task.strip():
        parser.error("provide a task argument or set OPENHANDS_TASK")

    api_key = os.getenv("LLM_API_KEY")
    if not api_key:
        parser.error("LLM_API_KEY environment variable is required")

    llm_config = {
        "model": os.getenv(
            "LLM_MODEL", "anthropic/claude-sonnet-4-5-20250929"
        ),
        "api_key": api_key,
        "usage_id": "sherry-openhands",
        "drop_params": True,
    }
    base_url = os.getenv("LLM_BASE_URL")
    if base_url:
        llm_config["base_url"] = base_url

    agent = get_default_agent(llm=LLM(**llm_config), cli_mode=True)
    conversation = Conversation(agent=agent, workspace=os.getcwd())
    conversation.send_message(task)
    logger.info("Starting OpenHands task")
    conversation.run()
    logger.info("OpenHands task completed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
