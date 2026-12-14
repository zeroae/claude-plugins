<!-- From mattpocock/skills (MIT), skills/engineering/setup-matt-pocock-skills/triage-labels.md at 26fa27ad68141638ee4bc87a99b37dbca79a13da, filled in for zae. -->
# Triage Labels

The skills speak in terms of five canonical triage roles. This file maps those roles to the actual label strings used in this repo's issue tracker.

| Label in mattpocock/skills | Label in our tracker      | Meaning                                                   |
| -------------------------- | ------------------------- | --------------------------------------------------------- |
| `needs-triage`             | `triage:needs-triage`     | Maintainer needs to evaluate this issue                   |
| `needs-info`               | `triage:needs-info`       | Waiting on reporter for more information                  |
| `ready-for-agent`          | `triage:ready-for-agent`  | Fully specified, ready for an AFK agent                   |
| `ready-for-human`          | `triage:ready-for-human`  | Requires human implementation                             |
| `wontfix`                  | `triage:wontfix`          | Will not be actioned                                      |
| (none)                     | `triage:parked`           | An idea parked on purpose: open, in no milestone          |

When a skill mentions a role (e.g. "apply the AFK-ready triage label"), use the corresponding label string from this table. Before you apply one in a session, run `../scripts/labels --apply` (the path is from this file's folder): it makes the labels the repo lacks.
