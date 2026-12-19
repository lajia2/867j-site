#!/usr/bin/env python3
"""Publish staged 867j.com articles to production on their scheduled day.

Usage:
  python scripts/publish_batch.py <slug> [slug...]        # publish now (stamp today's date)
  python scripts/publish_batch.py --dry-run <slug> [...]  # build+verify only, no git/IndexNow
  python scripts/publish_batch.py --apply-updates <slug> [...]  # also copy staged content updates

Pipeline (per run):
  1. Read finished drafts from .scratch/pending-publish/<game>/<slug>.md
  2. Stamp today's date + draft:false, write into content/guides/<game>/
  3. Optionally apply staged content updates from .scratch/pending-publish/updates/
  4. Hugo build (--gc --minify, NO --buildFuture) and local verification (HTML + sitemap)
  5. git commit + push (Cloudflare Pages auto-rebuilds on push to main)
  6. IndexNow submit for exactly these article URLs (Bing/Yandex, not Google)

Notes:
  - Drafts are pre-written and SEO-checked in advance but kept OUT of git until
    their publish day, so Hugo never sees a future-dated post. On publish day
    this script stamps the real (today's) date, which is why no --buildFuture
    is needed. Same mechanism as the other sites' timed publishing.
  - --apply-updates copies staged hub/index/legal pages that add inbound links
    to the newly published articles; apply it on the LAST batch of the set so
    no links point at not-yet-live articles.
  - --dry-run does steps 1-4 then removes written files; no git/IndexNow.
  - Live-site verification is done by the caller via WebFetch (curl cannot
    reach 867j.com through this proxy: HTTP 000).
"""
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STAGING = os.path.join(ROOT, ".scratch", "pending-publish")
UPDATES = os.path.join(STAGING, "updates")
HUGO = os.path.join(os.path.dirname(ROOT), "tools", "hugo.exe")
INDEXNOW = os.path.join(ROOT, "scripts", "indexnow_push.py")
PUBLIC_DIR = os.path.join(ROOT, "public")
SITEMAP = os.path.join(PUBLIC_DIR, "sitemap.xml")
LOG = os.path.join(STAGING, "publish-log.md")
BASE = "https://867j.com/guides/"
GAMES = ("counter-strike-2", "marvel-rivals", "deadlock")


def run(cmd, cwd=ROOT, check=True):
    print("$", " ".join(cmd))
    cp = subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = cp.stdout.decode("utf-8", "ignore")
    if out.strip():
        print(out.strip())
    if check and cp.returncode != 0:
        raise SystemExit(f"FAILED (exit {cp.returncode}): {' '.join(cmd)}")
    return cp.returncode, out


def stamp(text, today):
    text, n1 = re.subn(r"(?m)^date:\s*.*$", "date: " + today, text, count=1)
    text, n2 = re.subn(r"(?m)^draft:\s*.*$", "draft: false", text, count=1)
    if n1 != 1 or n2 != 1:
        raise SystemExit("frontmatter date/draft line not found exactly once")
    return text


def is_tracked(rel):
    cp = subprocess.run(["git", "ls-files", "--error-unmatch", rel],
                        cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return cp.returncode == 0


def main():
    args = sys.argv[1:]
    dry = False
    apply_updates = False
    while args and args[0].startswith("--"):
        if args[0] == "--dry-run":
            dry = True
        elif args[0] == "--apply-updates":
            apply_updates = True
        else:
            raise SystemExit(f"unknown flag: {args[0]}")
        args = args[1:]
    slugs = [a.strip() for a in args if a.strip()]
    if not slugs:
        raise SystemExit("usage: publish_batch.py [--dry-run] [--apply-updates] <slug> [slug...]")

    today = datetime.date.today().isoformat()
    print(f"== batch publish {today} dry_run={dry} apply_updates={apply_updates} slugs={slugs} ==\n")

    # map slug -> game dir
    slug_game = {}
    for game in GAMES:
        for fn in os.listdir(os.path.join(STAGING, game)) if os.path.isdir(os.path.join(STAGING, game)) else []:
            if fn.endswith(".md"):
                slug_game[fn[:-3]] = game

    written = []
    urls = []
    for slug in slugs:
        if slug not in slug_game:
            raise SystemExit(f"slug not found in staging: {slug}")
        game = slug_game[slug]
        src = os.path.join(STAGING, game, slug + ".md")
        rel = f"content/guides/{game}/{slug}.md"
        dst = os.path.join(ROOT, "content", "guides", game, slug + ".md")
        if is_tracked(rel):
            print(f"[skip] {slug}: already published (git-tracked); will only re-submit URL")
        else:
            text = open(src, encoding="utf-8").read()
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            open(dst, "w", encoding="utf-8").write(stamp(text, today))
            written.append(dst)
            print(f"[write] {slug} -> {rel} (date {today})")
        urls.append(BASE + game + "/" + slug + "/")

    update_files = []
    if apply_updates and not dry:
        print("\n-- applying staged content updates --")
        for root, dirs, files in os.walk(UPDATES):
            for fn in files:
                if not fn.endswith(".md"):
                    continue
                src = os.path.join(root, fn)
                rel = os.path.relpath(src, UPDATES)
                dst = os.path.join(ROOT, "content", rel)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                open(dst, "w", encoding="utf-8").write(open(src, encoding="utf-8").read())
                update_files.append(dst)
                print(f"[update] {rel}")

    print("\n-- Hugo build (--gc --minify, no --buildFuture) --")
    run([HUGO, "--gc", "--minify"])

    print("\n-- local verification --")
    sitemap = open(SITEMAP, encoding="utf-8").read()
    for slug, url in zip(slugs, urls):
        game = slug_game[slug]
        html = os.path.join(PUBLIC_DIR, "guides", game, slug, "index.html")
        ok_html = os.path.exists(html)
        ok_map = url in sitemap
        print(f"  {slug}: html={'OK' if ok_html else 'MISSING'} sitemap={'OK' if ok_map else 'MISSING'}")
        if not (ok_html and ok_map):
            raise SystemExit(f"local verification failed for {slug}")

    if dry:
        for p in written:
            os.remove(p)
        print("\nDRY RUN OK - written files removed, no git/IndexNow changes.")
        return

    print("\n-- git commit + push --")
    to_add = [os.path.relpath(p, ROOT) for p in written + update_files]
    run(["git", "add", "--"] + to_add)
    diff_rc, _ = run(["git", "diff", "--cached", "--quiet"], check=False)
    if diff_rc == 0:
        print("  nothing staged (all already published); skipping commit/push")
    else:
        msg = "Publish " + today + " batch: " + ", ".join(slugs)
        run(["git", "commit", "-m", msg])
        run(["git", "push", "origin", "main"])

    print("\n-- IndexNow --")
    run([sys.executable, INDEXNOW] + urls, check=False)

    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"\n## {today} {datetime.datetime.now().strftime('%H:%M')} dry_run=False apply_updates={apply_updates}\n")
        f.write("slugs: " + ", ".join(slugs) + "\n")
        for u in urls:
            f.write("- " + u + "\n")
    print("\nDONE. URLs:")
    for u in urls:
        print("  " + u)


if __name__ == "__main__":
    main()
