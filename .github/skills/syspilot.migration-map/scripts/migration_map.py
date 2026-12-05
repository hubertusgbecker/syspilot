#!/usr/bin/env python3
"""Migration order, work manifest and status from an edge list (standard library only)."""

import argparse
import heapq
import sys
from pathlib import Path


SPECIAL_SOURCES = ("scaffold", "support")


class InputError(Exception):
    pass


def read_lines(path, what):
    try:
        return Path(path).read_text(encoding="utf-8").splitlines()
    except OSError as error:
        raise InputError(f"cannot read {what} {path}: {error.strerror}")


def read_pairs(path, what, header):
    lines = read_lines(path, what)
    if header:
        if not lines or lines[0].split("\t") != list(header):
            raise InputError(f"{what} {path}: missing header {'<TAB>'.join(header)}")
        lines = lines[1:]
    pairs = []
    for number, line in enumerate(lines, 2 if header else 1):
        if not line.strip():
            continue
        columns = line.split("\t")
        if len(columns) != 2 or not columns[0] or not columns[1]:
            raise InputError(f"{what} {path}, line {number}: expected two tab-separated columns")
        pairs.append((columns[0], columns[1]))
    return pairs


def strongly_connected_components(nodes, successors):
    """Tarjan's algorithm without recursion; returns a list of sorted node lists."""
    index = {}
    low = {}
    on_stack = set()
    stack = []
    components = []
    counter = 0
    for root in sorted(nodes):
        if root in index:
            continue
        work = [(root, iter(sorted(successors[root])))]
        index[root] = low[root] = counter
        counter += 1
        stack.append(root)
        on_stack.add(root)
        while work:
            node, children = work[-1]
            advanced = False
            for child in children:
                if child not in index:
                    index[child] = low[child] = counter
                    counter += 1
                    stack.append(child)
                    on_stack.add(child)
                    work.append((child, iter(sorted(successors[child]))))
                    advanced = True
                    break
                if child in on_stack:
                    low[node] = min(low[node], index[child])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[node])
            if low[node] == index[node]:
                component = []
                while True:
                    member = stack.pop()
                    on_stack.discard(member)
                    component.append(member)
                    if member == node:
                        break
                components.append(sorted(component))
    return components


def build_graph(nodes, edges):
    successors = {node: set() for node in nodes}
    for source, target in edges:
        if source != target:
            successors[source].add(target)
    return successors


def ordered_batches(nodes, edges):
    successors = build_graph(nodes, edges)
    components = strongly_connected_components(nodes, successors)
    component_of = {node: i for i, members in enumerate(components) for node in members}
    needs = {i: set() for i in range(len(components))}
    needed_by = {i: set() for i in range(len(components))}
    for source, targets in successors.items():
        for target in targets:
            a, b = component_of[source], component_of[target]
            if a != b:
                needs[a].add(b)
                needed_by[b].add(a)
    ready = [(components[i][0], i) for i in needs if not needs[i]]
    heapq.heapify(ready)
    batches = []
    while ready:
        _, i = heapq.heappop(ready)
        batches.append(components[i])
        for dependent in needed_by[i]:
            needs[dependent].discard(i)
            if not needs[dependent]:
                heapq.heappush(ready, (components[dependent][0], dependent))
    return batches


def group_cycles(edges, groups):
    names = set(groups.values())
    successors = {name: set() for name in names}
    for source, target in edges:
        if groups[source] != groups[target]:
            successors[groups[source]].add(groups[target])
    cycles = [c for c in strongly_connected_components(names, successors) if len(c) > 1]
    return sorted(cycles, key=lambda c: c[0])


def cycles_text(cycles, unit):
    lines = [f"# strongly connected components > 1 {unit}: {len(cycles)}"]
    lines += ["\t".join(cycle) for cycle in cycles]
    return "\n".join(lines) + "\n"


def run_order(args):
    edges = read_pairs(args.edges, "edges", ("from", "to"))
    if args.nodes:
        nodes = {line.strip() for line in read_lines(args.nodes, "nodes") if line.strip()}
        for edge in edges:
            for name in edge:
                if name not in nodes:
                    raise InputError(f"edge node {name!r} is not listed in {args.nodes}")
    else:
        nodes = {name for edge in edges for name in edge}
    groups = None
    if args.groups:
        groups = dict(read_pairs(args.groups, "groups", None))
        missing = sorted(nodes - set(groups))
        if missing:
            raise InputError(f"node {missing[0]!r} is missing from {args.groups}")

    batches = ordered_batches(nodes, edges)
    outputs = {
        "order.txt": "# migration order: one batch per line, dependencies first\n"
        + "".join("\t".join(batch) + "\n" for batch in batches),
        "cycles.txt": cycles_text([b for b in batches if len(b) > 1], "file"),
    }
    if groups is not None:
        outputs["group-cycles.txt"] = cycles_text(group_cycles(edges, groups), "group")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for name, text in outputs.items():
        (out / name).write_text(text, encoding="utf-8")
    print(f"wrote {out}: {len(batches)} batches")


def parse_substitutions(values):
    substitutions = []
    for value in values:
        old, separator, new = value.partition("=")
        if not separator or not old:
            raise InputError(f"--sub must look like 'old=new', got {value!r}")
        substitutions.append((old, new))
    return substitutions


def run_manifest(args):
    substitutions = parse_substitutions(args.sub)
    rows = []
    for line in read_lines(args.order, "order"):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        for source in line.split("\t"):
            if not source:
                continue
            target = source
            for old, new in substitutions:
                target = target.replace(old, new)
            if target == source:
                raise InputError(f"derived target equals source for {source!r}; the substitutions did not apply")
            rows.append((source, target))
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("source\ttarget\n" + "".join(f"{s}\t{t}\n" for s, t in rows), encoding="utf-8")
    print(f"wrote {out}: {len(rows)} units")


def read_manifest(path):
    lines = read_lines(path, "manifest")
    if not lines or lines[0].split("\t") != ["source", "target"]:
        raise InputError(f"manifest {path}: missing header source<TAB>target")
    rows = []
    for number, line in enumerate(lines[1:], 2):
        if not line.strip():
            continue
        columns = line.split("\t")
        if len(columns) != 2 or not columns[0] or not columns[1]:
            raise InputError(f"manifest {path}, line {number}: expected two tab-separated columns")
        rows.append(columns)
    return rows


def run_status(args):
    rows = read_manifest(args.manifest)
    root = Path(args.root)
    missing = [target for _, target in rows if target != "none" and not (root / target).is_file()]
    print(f"done {len(rows) - len(missing)}")
    print(f"missing {len(missing)}")
    for target in missing:
        print(f"missing\t{target}")


def run_mark(args):
    if not (args.none or args.scaffold or args.support):
        raise InputError("mark needs at least one of --none, --scaffold, --support")
    rows = read_manifest(args.manifest)
    units = {source: row for row in rows for source in [row[0]] if source not in SPECIAL_SOURCES}
    for source in args.none:
        if source not in units:
            raise InputError(f"--none: {source!r} is not a unit row of the manifest")
    appended = [("scaffold", t) for t in args.scaffold] + [("support", t) for t in args.support]
    existing = {tuple(row) for row in rows}
    for row in appended:
        if not row[1].strip():
            raise InputError(f"--{row[0]}: empty path")
        if tuple(row) in existing:
            raise InputError(f"--{row[0]}: row for {row[1]!r} already exists")
        existing.add(tuple(row))
    for source in args.none:
        units[source][1] = "none"
    rows += [list(row) for row in appended]
    Path(args.manifest).write_text("source\ttarget\n" + "".join(f"{s}\t{t}\n" for s, t in rows), encoding="utf-8")
    print(f"wrote {args.manifest}: {len(args.none)} none, {len(appended)} appended")


def build_parser():
    top = argparse.ArgumentParser(description=__doc__)
    commands = top.add_subparsers(dest="command", required=True)
    order = commands.add_parser("order", help="write order.txt and cycles.txt from an edge list")
    order.add_argument("--edges", required=True)
    order.add_argument("--out", required=True)
    order.add_argument("--nodes")
    order.add_argument("--groups")
    order.set_defaults(run=run_order)
    manifest = commands.add_parser("manifest", help="write source and target rows from order.txt")
    manifest.add_argument("--order", required=True)
    manifest.add_argument("--out", required=True)
    manifest.add_argument("--sub", action="append", default=[], metavar="OLD=NEW")
    manifest.set_defaults(run=run_manifest)
    status = commands.add_parser("status", help="count manifest targets that exist on disk")
    status.add_argument("--manifest", required=True)
    status.add_argument("--root", required=True)
    status.set_defaults(run=run_status)
    mark = commands.add_parser("mark", help="write none, scaffold and support rows of the manifest")
    mark.add_argument("--manifest", required=True)
    mark.add_argument("--none", nargs="+", default=[], metavar="SOURCE")
    mark.add_argument("--scaffold", nargs="+", default=[], metavar="TARGET")
    mark.add_argument("--support", nargs="+", default=[], metavar="TARGET")
    mark.set_defaults(run=run_mark)
    return top


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        args.run(args)
    except InputError as error:
        print(f"migration_map: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
