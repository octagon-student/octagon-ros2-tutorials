#!/bin/bash
# Brings new lessons into your copy.  bash .github/get_new_lessons.sh <folder with the newest original>
# It refreshes the pages and the tests, and adds files you don't have yet. It never changes your programs.
set -e
new="$1"
[ -d "$new/lessons" ] || { echo "No lessons found in '$new'"; exit 1; }
(cd "$new" && git ls-files) | while IFS= read -r file; do
  case "$file" in
    .github/*) continue ;;                              # GitHub does not let a workflow change these
    docs/*) continue ;;                                 # the web page of the original
    README.md | lessons/* | */test/*) ;;                # always the newest
    *) [ -e "$file" ] && continue ;;                    # yours stays as it is
  esac
  cmp -s "$new/$file" "$file" && continue
  mkdir -p "$(dirname "$file")"
  cp "$new/$file" "$file"
  echo "$file"
done
