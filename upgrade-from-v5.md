# Upgrade a version 5 project

1. Record your installed v5 tag and installer. Close active agents and back up the project, its hidden project state and its board. Verify the backup opens on a separate machine or isolated copy before switching.
2. Install the 6.1.183 suite for your system. Start a fresh terminal and run `gald3r --version`. Check the command resolves to the new binary.
3. From the existing project directory run `gald3r upgrade --dry-run`. Read the source board, project identity, proposed database changes and machine switch. Resolve unexpected identities, open writers or unreadable items before proceeding.
4. Run `gald3r upgrade` interactively. Review the prompts, including any unsaved SQLite changes. Start with one project. Keep the recovery paths printed by the command.
5. Compare task and bug counts, descriptions, history and attachments with the original. Open the project with Claude Code or Cursor and verify board access. Keep your backup through acceptance.

If verification fails, stop writes and preserve the upgrade output and any post-upgrade work. Restore the verified v5 backup in an isolated location with its matching v5 tools before switching back. Changing the latest download on GitHub does not restore a migrated board.

Version 6 receives fixes from launch. Historical version 5 packages remain available by tag. Report migration failures with the two versions and the failing step, omitting board data and credentials.

## Unattended setup after upgrading

Existing 6.0 scripts can continue to run `gald3r setup --sdlc full`. For a new project, the CLI prints that it assumed `software_development`. To set the type explicitly, run `gald3r setup --scaffold software_development --sdlc full`. Setup on an existing project uses its recorded type, and a repair without workflow flags preserves its recorded workflow.

## Multiple projects and error reports

Run `gald3r upgrade --all` to process registered projects one at a time. For a first migration, use `gald3r upgrade --dry-run` inside one project, review its plan, then run `gald3r upgrade`. Verify the imported board and bug history before upgrading the remaining projects.

If the command refuses the upgrade, keep its log and the original database files, including any SQLite WAL files. From the project directory, prepare a report with `gald3r gfix --command "gald3r upgrade"`. Review the local draft before submitting with `gald3r gfix --confirm`.
