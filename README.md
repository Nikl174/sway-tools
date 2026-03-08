# Sway-Tools

Some simple scripts improving sway experience

## Tools

- `./sway-new-workspace.py` a small python script creating a new workspaces on the smallest available number, inspired [from here](https://github.com/nzig/sway-new-workspace) but wanted a script version (no building required, just python)
    ```bash
    usage: sway-new-workspace.py [-h] [-m] [-f]

    Returns the smallest currently not used workspace-number, also used for fokusing/creating and/or moving the current window into

    options:
      -h, --help            show this help message and exit
      -m, --move            move the currently focused window to the new workspace (NO FOKUS!)
      -f, --focus, -c, --create
                            create/focus the new workspace
    ```
    e.g. usage in `~./config/sway/config`
    ```sway
    bindsym $mod+n exec sway-new-workspace.py --create
    bindsym $mod+Shift+n exec sway-new-workspace.py --move --focus
    ```
