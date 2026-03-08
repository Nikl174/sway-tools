#!/usr/bin/env python3
from PyQt5.QtCore import ws
import sys
from collections import deque
import subprocess
import json
import logging
from argparse import ArgumentParser, Namespace
from typing import Set

# dependency: swaymsg

START_WS_NUM = 1
MAX_WORKSPACE = 20
# using swaymsg to interact with swayipc
GET_WORKSPACE_CMD = ["swaymsg", "-t", "get_workspaces"]
FOCUS_WORKSPACE_BASE_CMD = ["swaymsg", "workspace"]
MOVE_TO_WORKSPACE_BASE_CMD = ["swaymsg", "move", "window", "to", "workspace"]


def main():
    logging.basicConfig(format="%(levelname)s: %(message)s", level=logging.ERROR)
    args = parse_cli()

    ws_num = get_min_workspace_num(MAX_WORKSPACE)
    if ws_num < 0:
        sys.exit(1)

    if args.move:
        move_cmd = MOVE_TO_WORKSPACE_BASE_CMD
        move_cmd.append(str(ws_num))
        subprocess.run(move_cmd)
    if args.focus:
        focus_cmd = FOCUS_WORKSPACE_BASE_CMD
        focus_cmd.append(str(ws_num))
        subprocess.run(focus_cmd)

    print(ws_num)
    sys.exit()


def parse_cli() -> Namespace:
    """
    construct the CLI and return the parsed arguments
    """
    parser = ArgumentParser(
        description="Returns the smallest currently not used workspace-number, also used for fokusing/creating and/or moving the current window into",
    )
    parser.add_argument(
        "-m",
        "--move",
        help="move the currently focused window to the new workspace (NO FOKUS!)",
        action="store_true",
    )
    parser.add_argument(
        "-f",
        "--focus",
        "-c",
        "--create",
        help="create/focus the new workspace",
        action="store_true",
    )

    return parser.parse_args()


def get_min_workspace_num(max_workspace_num: int) -> int:
    """
    finds smallest available new workspace number

    max_workspace_num: maximum number for which workspace are returned

    return: number of the smallest workspace or -1, if max_workspace_num is reached or on error

    """
    WS_NUMBER_KEY = "num"

    # get json output from command to get current workspaces
    try:
        ws_cmd = subprocess.run(GET_WORKSPACE_CMD, capture_output=True)
        ws_cmd.check_returncode()
    except Exception as e:
        logging.error(f"Error getting workspaces!")
        logging.debug(f"{e.__class__.__name__}: {e}")
        return -1

    # convert command output to json
    try:
        ws_json_str = ws_cmd.stdout.decode("utf-8")
        ws_json = json.loads(ws_json_str)
        # check
        ws_json[0][WS_NUMBER_KEY]
    except Exception as e:
        logging.error(f"Error decoding workspace json output!")
        logging.debug(f"{e.__class__.__name__}: {e}")
        return -1

    # create a set with current workspace numbers
    workspace_num_set = set()
    for workspace in ws_json:
        workspace_num_set.add(workspace[WS_NUMBER_KEY])

    # find the smallest number not in the set
    for i in range(START_WS_NUM, max_workspace_num):
        if i not in workspace_num_set:
            return i
    return -1


if __name__ == "__main__":
    main()
