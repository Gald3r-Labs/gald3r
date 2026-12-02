# Upgrade a version 5 project

1. Record your installed v5 tag and installer. Close active agents and back up the project, its hidden project state and its board. Verify the backup opens on a separate machine or isolated copy before switching.
2. Install the 6.0.0 suite for your system. Start a fresh terminal and run `gald3r --version`. Check the command resolves to the new binary.
3. From the existing project directory run `gald3r upgrade --dry-run`. Read the source board, project identity, proposed database changes and machine switch. Resolve unexpected identities, open writers or unreadable items before proceeding.
4. Run `gald3r upgrade` interactively. Review the prompts, including any unsaved SQLite changes. Start with one project. Keep the recovery paths printed by the command.
5. Compare task and bug counts, descriptions, history and attachments with the original. Open the project with Claude Code or Cursor and verify board access. Keep your backup through acceptance.

If verification fails, stop writes and preserve the upgrade output and any post-upgrade work. Restore the verified v5 backup in an isolated location with its matching v5 tools before switching back. Changing the latest download on GitHub does not restore a migrated board.

Version 6 receives fixes from launch. Historical version 5 packages remain available by tag. Report migration failures with the two versions and the failing step, omitting board data and credentials.
