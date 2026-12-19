[Portfolio](../../../README.md) · [All cases](../../../docs/project-index.md) · [Linux & service operations](../../../docs/project-index.md#linux--service-operations)

![Linux & service operations — 7 documented cases in this track](../../../assets/portfolio/linux-services.svg)

# Linux archive creation and restore verification

| Technical focus | Documented outcome / scope |
|---|---|
| Tar archives and file-level recovery | Four test files restored |

**Hands-on server administration coursework · historical evidence**

## Objective
Practice an actual file-level backup and restore separate from the game's scheduled backup workflow.

The source records show four test files created in an exercise directory, archived into a gzip-compressed tar file, archive entries inspected, original test files removed, then extraction and file listing. All four filenames were visible after restoration.

## Independent safe reproduction
The following uses a new temporary directory and never removes original files:
```sh
lab=$(mktemp -d)
mkdir -p "$lab/source" "$lab/restored"
printf 'test A\n' > "$lab/source/file1.txt"
printf 'test B\n' > "$lab/source/file2.txt"
printf 'test C\n' > "$lab/source/file3.txt"
printf 'test D\n' > "$lab/source/file4.txt"
tar -czf "$lab/backup.tar.gz" -C "$lab/source" .
tar -tzf "$lab/backup.tar.gz"
tar -xzf "$lab/backup.tar.gz" -C "$lab/restored"
diff -r "$lab/source" "$lab/restored"
```

## Result and limitations
Four files were restored in the documented lab. The original evidence verifies filenames, not checksums or disaster recovery for an application; the independent example adds a content comparison. Neither exercise demonstrates off-site retention or a production recovery objective.


## Additional evidence (historical, public-safe excerpts)

- [Original listing after extraction; login prompt, hostname and exercise text excluded.](evidence/restored-files.jpg)

## Next acceptance check (proposed)

Capture the exit status of a recursive content comparison or hashes from a new isolated test; retain an original copy and distinguish file recovery from application recovery.

[Project index](../../../docs/project-index.md) · [Portfolio](../../../README.md)

---

**Continue exploring:** [Previous: Linux performance and log analysis](../linux-performance-log-analysis/README.md) · [All cases](../../../docs/project-index.md)
