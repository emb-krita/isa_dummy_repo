"""Read a pinned snapshot of the ISA fixture using the GitHub REST API."""

import argparse
import base64
import json
import os
import re
import sys
from dataclasses import dataclass
from typing import Literal
from urllib.error import URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

ISA_FILES = ("README.md", "requirements.md", "isa.py", "test_isa.py")


@dataclass(frozen=True)
class ChangeRequest:
    source: Literal["user", "supervisor"]
    requirement: str

    def __post_init__(self) -> None:
        if self.source not in ("user", "supervisor") or not self.requirement.strip():
            raise ValueError("Provide a user or supervisor source and a non-empty requirement.")


@dataclass(frozen=True)
class CoderInput:
    change: ChangeRequest
    commit_sha: str
    files: dict[str, str]


class GitHubReader:
    def __init__(self, repository: str, token: str) -> None:
        if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9_.-]+", repository):
            raise ValueError("Repository must be in owner/repo format.")
        if repository.split("/")[1] in (".", "..") or not token.strip():
            raise ValueError("Provide a valid repository and a read-only GitHub token.")
        self._base = f"https://api.github.com/repos/{repository}"
        self._token = token

    def _get(self, path: str) -> dict[str, object]:
        request = Request(self._base + path, headers={"Accept": "application/vnd.github+json"})
        request.add_unredirected_header("Authorization", f"Bearer {self._token}")
        with urlopen(request, timeout=15) as response:
            data = json.load(response)
        if not isinstance(data, dict):
            raise ValueError("GitHub returned an unexpected response.")
        return data

    def prepare(self, change: ChangeRequest, ref: str = "main") -> CoderInput:
        sha = self._get(f"/commits/{quote(ref, safe='')}").get("sha")
        if not isinstance(sha, str) or not re.fullmatch(r"[a-f0-9]{40}", sha):
            raise ValueError("GitHub did not return a valid commit SHA.")

        files = {}
        for path in ISA_FILES:
            data = self._get(f"/contents/{path}?ref={sha}")
            content = data.get("content")
            if data.get("type") != "file" or data.get("encoding") != "base64" or not isinstance(content, str):
                raise ValueError(f"GitHub did not return a readable file: {path}")
            files[path] = base64.b64decode("".join(content.split()), validate=True).decode("utf-8")
        return CoderInput(change, sha, files)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repository", help="Approved private GitHub repository (owner/repo)")
    parser.add_argument("--ref", default="main")
    parser.add_argument("--source", choices=("user", "supervisor"), default="user")
    parser.add_argument("--requirement", required=True)
    args = parser.parse_args()
    try:
        reader = GitHubReader(args.repository, os.environ.get("GITHUB_TOKEN", ""))
        context = reader.prepare(ChangeRequest(args.source, args.requirement), args.ref)
    except (ValueError, URLError, TimeoutError) as error:
        print(f"Could not read ISA snapshot: {error}", file=sys.stderr)
        return 1
    print(json.dumps({
        "source": context.change.source,
        "commit_sha": context.commit_sha,
        "files": list(context.files),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
