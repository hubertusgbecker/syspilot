---
name: syspilot.migration-map
description: >
  Migration order and work manifest from an edge list: dependencies first,
  cycles as batches, group cycles reported apart. Standard library only.
  USE FOR: phase 2 (map and rules) of a Migration Contract.
requirements: [SYSP_REQ_MIGRATION_MAP]
---

# Migration Map

The script computes the migration order and the work manifest of a [Migration Contract](../../../docs/Example%20Contracts/migration.md) from an edge list. The result is the same for every language and the same bytes for the same input.

It does not extract edges from source code. That depends on the language, so each migration writes its own extraction (imports, include directives, build files), covers in-repo files only, and has it checked by two separate reviewers before the map is used.

## Order

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py order --edges edges.tsv --out migration/depmap [--nodes nodes.txt] [--groups groups.tsv]
```

- `edges.tsv` has the header `from` and `to`; a row means that `from` depends on `to`. Duplicate rows count once; an edge from a path to itself is ignored.
- `--nodes` lists one path per line, so files without edges are in the order. With it, an edge that names an unlisted path is an error.
- `order.txt` has one batch per line, paths tab-separated, dependencies first. A batch is a strongly connected component, so a cycle is one batch. Independent batches are ordered by their first path.
- `cycles.txt` lists the batches of more than one path.
- `--groups` is a tab-separated list of `path` and `group` that covers every node. It adds `group-cycles.txt`: cycles between groups, ignoring edges inside a group.

## Manifest

```
python .github/skills/syspilot.migration-map/scripts/migration_map.py manifest --order migration/depmap/order.txt --out migration/manifest.tsv --sub 'src/=lib/' --sub '.py=.ts'
```

It writes `source` and `target` rows in the order of `order.txt`. Each `--sub OLD=NEW` is a plain string replacement, applied in the given order; together they encode the rulebook's naming rules. It refuses to write when a target equals its source.

## Failures

A missing input, a row without two columns, a missing header, a node missing from `--groups`, an unlisted edge node with `--nodes`, or a `--sub` without `=` or with an empty left side: exit status 1, a message on standard error, and no output file.
